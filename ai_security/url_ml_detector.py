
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

    # Keep URLs from the same registered domain
    # together in either training or testing.
    splitter = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    train_indices, test_indices = next(
        splitter.split(X, y, groups)
    )

    X_train = X.iloc[train_indices]
    X_test = X.iloc[test_indices]

    y_train = y.iloc[train_indices]
    y_test = y.iloc[test_indices]

    print("\nTraining samples:", len(X_train))
    print("Testing samples:", len(X_test))

    print(
        "Overlapping domains:",
        len(
            set(groups.iloc[train_indices])
            & set(groups.iloc[test_indices])
        )
    )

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

    results = {}

    best_model = None
    best_model_name = None
    best_f1 = -1

    for name, model in models.items():

        print(f"\nTraining {name}...")

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        probabilities = model.predict_proba(X_test)[:, 1]

        metrics = {
            "accuracy": accuracy_score(
                y_test, predictions
            ),
            "precision": precision_score(
                y_test, predictions, zero_division=0
            ),
            "recall": recall_score(
                y_test, predictions, zero_division=0
            ),
            "f1_score": f1_score(
                y_test, predictions, zero_division=0
            ),
            "roc_auc": roc_auc_score(
                y_test, probabilities
            )
        }

        results[name] = metrics

        print(f"\n{name} results:")

        for metric, value in metrics.items():
            print(f"{metric}: {value:.4f}")

        print("\nConfusion Matrix:")

        print(confusion_matrix(
            y_test,
            predictions,
            labels=[0, 1]
        ))

        print("\nClassification Report:")

        print(classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["Legitimate", "Phishing"],
            zero_division=0
        ))

        if metrics["f1_score"] > best_f1:

            best_f1 = metrics["f1_score"]
            best_model = model
            best_model_name = name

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
        "split_strategy": "StratifiedGroupKFold",
        "n_splits": 5
    }

    joblib.dump(artifact, MODEL_PATH)

    print("\n================================")
    print("Training completed!")
    print("Best model:", best_model_name)
    print("Best F1-score:", round(best_f1, 4))
    print("Saved model to:", MODEL_PATH)
    print("================================")

    return artifact


if __name__ == "__main__":
    train_and_save()
