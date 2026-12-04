
from functools import lru_cache
from pathlib import Path

import pandas as pd

from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC


DATA_PATH = Path(__file__).with_name("phishing_email.csv")


def load_data():
    data = pd.read_csv(DATA_PATH, low_memory=False)

    required_columns = ["text_combined", "label"]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing column: {column}")

    data = data.dropna(subset=required_columns).copy()

    data["text_combined"] = data["text_combined"].astype(str).str.strip()
    data = data[data["text_combined"] != ""].copy()

    data["label"] = pd.to_numeric(data["label"], errors="coerce")

    data = data.dropna(subset=["label"]).copy()
    data["label"] = data["label"].astype(int)

    before = len(data)
    data = data.drop_duplicates(subset=["text_combined"], keep="first").copy()
    print("Removed duplicate emails:", before - len(data))

    # 0 = Legitimate, 1 = Phishing/Spam
    data["label"] = data["label"].map({
        0: "legitimate",
        1: "phishing"
    })

    data = data.dropna(subset=["label"])

    if data["label"].nunique() != 2:
        raise ValueError("Both classes are required.")

    print("Dataset loaded successfully!")
    print("Total emails:", len(data))
    print(data["label"].value_counts())

    return data


def build_models():
    return {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Naive Bayes": MultinomialNB(),
        "Linear SVM": CalibratedClassifierCV(
            estimator=LinearSVC(),
            method="sigmoid",
            cv=3,
            ensemble=False
        )
    }


def split_training_data(data):
    features = data["text_combined"]
    labels = data["label"]

    X_train_validation, X_test, y_train_validation, y_test = train_test_split(
        features,
        labels,
        test_size=0.20,
        random_state=42,
        stratify=labels
    )
    X_train, X_validation, y_train, y_validation = train_test_split(
        X_train_validation,
        y_train_validation,
        test_size=0.25,
        random_state=43,
        stratify=y_train_validation
    )

    return X_train, X_validation, X_test, y_train, y_validation, y_test


@lru_cache(maxsize=1)
def prepare_training_data():
    return split_training_data(load_data())


def train_model_by_name(name):
    models = build_models()
    if name not in models:
        raise ValueError(f"Unsupported phishing model: {name}")

    X_train, X_validation, _, y_train, y_validation, _ = prepare_training_data()
    training_data = pd.concat([X_train, X_validation])
    training_labels = pd.concat([y_train, y_validation])
    training_data = training_labels.to_frame(name="label").assign(
        text_combined=training_data
    ).groupby(
        "label",
        group_keys=False
    ).sample(n=6000, random_state=42)
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=50000,
        min_df=2,
        sublinear_tf=True
    )
    X_train_features = vectorizer.fit_transform(
        training_data["text_combined"]
    )
    classifier = models[name]
    classifier.fit(X_train_features, training_data["label"])

    return Pipeline([
        ("tfidf", vectorizer),
        ("classifier", classifier)
    ])


def train_and_evaluate():
    (
        X_train,
        X_validation,
        X_test,
        y_train,
        y_validation,
        y_test
    ) = prepare_training_data()
    selection_vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=50000,
        min_df=2,
        sublinear_tf=True
    )
    X_train_features = selection_vectorizer.fit_transform(X_train)
    X_validation_features = selection_vectorizer.transform(X_validation)
    validation_f1_scores = {}

    for name, classifier in build_models().items():
        print(f"Selecting {name} using validation data...")
        classifier.fit(X_train_features, y_train)
        validation_predictions = classifier.predict(X_validation_features)
        validation_f1_scores[name] = f1_score(
            y_validation,
            validation_predictions,
            pos_label="phishing",
            zero_division=0
        )

    selected_model_name = max(
        validation_f1_scores,
        key=validation_f1_scores.get
    )
    X_train_validation = pd.concat([X_train, X_validation])
    y_train_validation = pd.concat([y_train, y_validation])
    final_vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=50000,
        min_df=2,
        sublinear_tf=True
    )
    X_train_validation_features = final_vectorizer.fit_transform(
        X_train_validation
    )
    X_test_features = final_vectorizer.transform(X_test)
    results = []
    trained_models = {}

    for name, classifier in build_models().items():
        print(f"Final evaluation for {name}...")
        classifier.fit(X_train_validation_features, y_train_validation)
        model = Pipeline([
            ("tfidf", final_vectorizer),
            ("classifier", classifier)
        ])
        predictions = classifier.predict(X_test_features)
        cm = confusion_matrix(
            y_test,
            predictions,
            labels=["legitimate", "phishing"]
        )

        tn, fp, fn, tp = cm.ravel()

        results.append({
            "Model": name,
            "Accuracy": round(
                accuracy_score(y_test, predictions), 4
            ),
            "Precision": round(
                precision_score(
                    y_test, predictions,
                    pos_label="phishing",
                    zero_division=0
                ), 4
            ),
            "Recall": round(
                recall_score(
                    y_test, predictions,
                    pos_label="phishing",
                    zero_division=0
                ), 4
            ),
            "F1 Score": round(
                f1_score(
                    y_test, predictions,
                    pos_label="phishing",
                    zero_division=0
                ), 4
            ),
            "Validation F1 Score": round(
                float(validation_f1_scores[name]), 4
            ),
            "Selected": name == selected_model_name,
            "True Negative": int(tn),
            "False Positive": int(fp),
            "False Negative": int(fn),
            "True Positive": int(tp)
        })

        trained_models[name] = model

    return trained_models, pd.DataFrame(results)


def train_model():
    models, results = train_and_evaluate()

    print("\nMODEL COMPARISON")
    print(results.to_string(index=False))

    selected = results.loc[results["Selected"]]
    return models[selected.iloc[0]["Model"]]

def explain_message(model, message, top_n=8):
    """
    Explain the prediction using the contribution
    of individual words in the message.
    """

    vectorizer = model.named_steps["tfidf"]
    classifier = model.named_steps["classifier"]

    message_vector = vectorizer.transform([message])
    feature_names = vectorizer.get_feature_names_out()

    if isinstance(classifier, CalibratedClassifierCV):
        classifier = classifier.calibrated_classifiers_[0].estimator

    if hasattr(classifier, "coef_"):
        # Logistic Regression or calibrated Linear SVM
        weights = classifier.coef_[0]

        if classifier.classes_[1] != "phishing":
            weights = -weights

    elif hasattr(classifier, "feature_log_prob_"):
        # Naive Bayes
        classes = list(classifier.classes_)
        phishing_index = classes.index("phishing")
        legitimate_index = classes.index("legitimate")

        weights = (
            classifier.feature_log_prob_[phishing_index]
            - classifier.feature_log_prob_[legitimate_index]
        )

    else:
        return {
            "phishing_indicators": [],
            "legitimate_indicators": []
        }

    contributions = message_vector.toarray()[0] * weights

    phishing_terms = []
    legitimate_terms = []

    for index, contribution in enumerate(contributions):

        if contribution > 0:
            phishing_terms.append({
                "word": feature_names[index],
                "impact": round(float(contribution), 4)
            })

        elif contribution < 0:
            legitimate_terms.append({
                "word": feature_names[index],
                "impact": round(float(abs(contribution)), 4)
            })

    phishing_terms.sort(
        key=lambda item: item["impact"],
        reverse=True
    )

    legitimate_terms.sort(
        key=lambda item: item["impact"],
        reverse=True
    )

    return {
        "phishing_indicators": phishing_terms[:top_n],
        "legitimate_indicators": legitimate_terms[:top_n]
    }


def predict_message(model, message):

    if not isinstance(message, str) or not message.strip():
        raise ValueError("Please enter a valid message.")

    prediction = model.predict([message])[0]

    classifier = model.named_steps["classifier"]

    probabilities = model.predict_proba([message])[0]
    scores = dict(zip(classifier.classes_, probabilities))
    phishing_score = float(scores["phishing"])

    explanation = explain_message(model, message)

    return {
        "result": (
            "Potential Phishing"
            if prediction == "phishing"
            else "Likely Legitimate"
        ),
        "predicted_label": prediction,
        "phishing_score": round(phishing_score, 3),
        "explanation": explanation
    }


