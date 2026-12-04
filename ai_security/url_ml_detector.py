
from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
)
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from ai_security.url_features import (
    extract_url_features,
    extract_domain,
)


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "url_dataset.csv"
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "url_detector.joblib"


def get_domain_group(url):
    """Return the registered domain used for grouped splitting."""

    normalized_url = (
        url if "://" in url else "http://" + url
    )

    hostname = __import__("urllib.parse", fromlist=["urlsplit"]).urlsplit(
        normalized_url
    ).hostname

    if not hostname:
        return str(url)

    extracted = extract_domain(hostname)

    if extracted.domain and extracted.suffix:
        return f"{extracted.domain}.{extracted.suffix}"

    return hostname.lower()


def split_grouped_data(X, y, groups):
    test_splitter = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )
    train_validation_indices, test_indices = next(
        test_splitter.split(X, y, groups)
    )

    train_validation_groups = groups.iloc[train_validation_indices]
    validation_splitter = StratifiedGroupKFold(
        n_splits=4,
        shuffle=True,
        random_state=43
    )
    train_relative_indices, validation_relative_indices = next(
        validation_splitter.split(
            X.iloc[train_validation_indices],
            y.iloc[train_validation_indices],
            train_validation_groups
        )
    )
    train_indices = train_validation_indices[train_relative_indices]
    validation_indices = train_validation_indices[validation_relative_indices]

    for split_name, indices in (
        ("training", train_indices),
        ("validation", validation_indices),
        ("test", test_indices)
    ):
        if y.iloc[indices].nunique() != 2:
            raise ValueError(
                f"The URL {split_name} split must contain both classes."
            )

    train_groups = set(groups.iloc[train_indices])
    validation_groups = set(groups.iloc[validation_indices])
    test_groups = set(groups.iloc[test_indices])
    if (
        train_groups & validation_groups
        or train_groups & test_groups
        or validation_groups & test_groups
    ):
        raise ValueError("Registered domains overlap between URL data splits.")

    return train_indices, validation_indices, test_indices


def train_and_save():

    print("Loading URL dataset...")

    df = pd.read_csv(DATA_PATH)

    # Remove missing labels and duplicated URLs.
    df = df.dropna(subset=["URL", "ClassLabel"])
    df = df.drop_duplicates(subset=["URL"]).copy()

    # Dataset labels:
    # 0 = Phishing
    # 1 = Legitimate
    # Convert to:
    # 1 = Phishing
    # 0 = Legitimate
    y = (df["ClassLabel"] == 0).astype(int)

    print("Extracting URL features...")

    feature_records = []

    valid_indices = []

    for index, url in df["URL"].items():

        try:
            features = extract_url_features(url)
            feature_records.append(features)
            valid_indices.append(index)

        except ValueError:
            continue

    df = df.loc[valid_indices].copy()
    y = y.loc[valid_indices]

    X = pd.DataFrame(feature_records, index=valid_indices)

    # Group URLs by registered domain.
    groups = df["URL"].apply(get_domain_group)

    print("\nDataset shape after cleaning:", X.shape)

    print("\nTarget distribution:")
    print(
        y.value_counts().rename({
            1: "Phishing",
            0: "Legitimate"
        })
    )

    print("\nUnique domains:", groups.nunique())

    train_indices, validation_indices, test_indices = split_grouped_data(
        X,
        y,
        groups
    )
    X_train = X.iloc[train_indices]
    X_validation = X.iloc[validation_indices]
    X_test = X.iloc[test_indices]
    y_train = y.iloc[train_indices]
    y_validation = y.iloc[validation_indices]
    y_test = y.iloc[test_indices]

    print("\nTraining samples:", len(X_train))
    print("Validation samples:", len(X_validation))
    print("Testing samples:", len(X_test))

    models = {

        "Logistic Regression": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            ))
        ]),

        "Random Forest": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("classifier", RandomForestClassifier(
                n_estimators=150,
                max_depth=18,
                min_samples_leaf=2,
                class_weight="balanced_subsample",
                n_jobs=-1,
                random_state=42
            ))
        ])
    }

    validation_f1_scores = {}

    for name, model in models.items():

        print(f"\nSelecting {name} using validation data...")
        model.fit(X_train, y_train)
        validation_predictions = model.predict(X_validation)
        validation_f1_scores[name] = f1_score(
            y_validation,
            validation_predictions,
            zero_division=0
        )
        print(
            f"{name} validation F1: "
            f"{validation_f1_scores[name]:.4f}"
        )

    best_model_name = max(
        validation_f1_scores,
        key=validation_f1_scores.get
    )
    train_validation_indices = list(train_indices) + list(validation_indices)
    X_train_validation = X.iloc[train_validation_indices]
    y_train_validation = y.iloc[train_validation_indices]

    final_models = {}
    for name in models:
        final_model = models[name]
        final_model.fit(X_train_validation, y_train_validation)
        final_models[name] = final_model

    results = {}
    for name, model in final_models.items():
        predictions = model.predict(X_test)
        probabilities = model.predict_proba(X_test)[:, 1]
        metrics = {
            "accuracy": accuracy_score(y_test, predictions),
            "precision": precision_score(
                y_test, predictions, zero_division=0
            ),
            "recall": recall_score(
                y_test, predictions, zero_division=0
            ),
            "f1_score": f1_score(
                y_test, predictions, zero_division=0
            ),
            "roc_auc": roc_auc_score(y_test, probabilities),
            "validation_f1_score": validation_f1_scores[name],
            "selected": name == best_model_name
        }
        results[name] = metrics

        print(f"\n{name} untouched test results:")
        for metric, value in metrics.items():
            print(f"{metric}: {value}")

        print("\nTest Confusion Matrix:")
        print(confusion_matrix(y_test, predictions, labels=[0, 1]))
        print("\nTest Classification Report:")
        print(classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["Legitimate", "Phishing"],
            zero_division=0
        ))

    best_model = final_models[best_model_name]

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    artifact = {
        "model": best_model,
        "model_name": best_model_name,
        "feature_columns": list(X.columns),
        "metrics": results,
        "label_mapping": {
            0: "Legitimate",
            1: "Phishing"
        },
        "split_strategy": (
            "StratifiedGroupKFold by registered domain: "
            "60% train, 20% validation, 20% test"
        ),
        "selection_metric": "validation_f1_score",
        "test_metrics_are_final": True
    }

    joblib.dump(artifact, MODEL_PATH)
    best_validation_f1 = validation_f1_scores[best_model_name]

    print("\n================================")
    print("Training completed!")
    print("Best model:", best_model_name)
    print("Best validation F1-score:", round(best_validation_f1, 4))
    print("Saved model to:", MODEL_PATH)
    print("================================")

    return artifact


if __name__ == "__main__":
    train_and_save()
