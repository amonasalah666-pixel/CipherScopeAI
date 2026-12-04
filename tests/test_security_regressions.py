import base64
from pathlib import Path

import pandas as pd
import pytest
from fastapi.testclient import TestClient

import api
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline

from ai_security.phishing_detector import (
    build_models,
    predict_message,
    split_training_data,
)
from ai_security.url_features import extract_url_features
from ai_security.url_ml_detector import split_grouped_data
from modern_crypto.elgamal_crypto import (
    elgamal_decrypt,
    elgamal_encrypt,
    generate_elgamal_keys,
)

client = TestClient(api.app)


def test_phishing_split_reserves_stratified_validation_and_test_sets():
    data = pd.DataFrame({
        "text_combined": [f"message {index}" for index in range(200)],
        "label": ["legitimate"] * 100 + ["phishing"] * 100,
    })

    X_train, X_validation, X_test, y_train, y_validation, y_test = (
        split_training_data(data)
    )

    assert (len(X_train), len(X_validation), len(X_test)) == (120, 40, 40)
    assert set(X_train).isdisjoint(X_validation)
    assert set(X_train).isdisjoint(X_test)
    assert set(X_validation).isdisjoint(X_test)
    assert y_train.value_counts().to_dict() == {
        "legitimate": 60,
        "phishing": 60,
    }
    assert y_validation.value_counts().to_dict() == {
        "legitimate": 20,
        "phishing": 20,
    }
    assert y_test.value_counts().to_dict() == {
        "legitimate": 20,
        "phishing": 20,
    }


def test_url_splits_keep_registered_domains_disjoint():
    groups = pd.Series(
        [
            f"{label}-domain-{domain}"
            for label in ("legitimate", "phishing")
            for domain in range(100)
            for _ in range(2)
        ]
    )
    labels = pd.Series(
        [
            class_label
            for class_label in (0, 1)
            for _ in range(200)
        ]
    )
    features = pd.DataFrame({"feature": range(len(labels))})

    train_indices, validation_indices, test_indices = split_grouped_data(
        features,
        labels,
        groups
    )

    train_groups = set(groups.iloc[train_indices])
    validation_groups = set(groups.iloc[validation_indices])
    test_groups = set(groups.iloc[test_indices])
    assert train_groups.isdisjoint(validation_groups)
    assert train_groups.isdisjoint(test_groups)
    assert validation_groups.isdisjoint(test_groups)
    assert labels.iloc[train_indices].nunique() == 2
    assert labels.iloc[validation_indices].nunique() == 2
    assert labels.iloc[test_indices].nunique() == 2


def test_url_model_endpoint_exposes_validation_selection_metadata(monkeypatch):
    artifact = {
        "model_name": "Random Forest",
        "split_strategy": "StratifiedGroupKFold: 60/20/20",
        "selection_metric": "validation_f1_score",
        "test_metrics_are_final": True,
        "feature_columns": ["feature"],
        "metrics": {
            "Random Forest": {
                "accuracy": 0.9,
                "validation_f1_score": 0.88,
                "selected": True,
            },
            "Logistic Regression": {
                "accuracy": 0.85,
                "validation_f1_score": 0.8,
                "selected": False,
            },
        },
    }
    monkeypatch.setattr(api, "get_cached_url_model", lambda: artifact)

    response = client.get("/api/security/url/models")

    assert response.status_code == 200
    result = response.json()
    assert result["selection_metric"] == "validation_f1_score"
    assert result["test_metrics_are_final"] is True
    assert result["comparison"][0]["selected"] is True
    assert result["comparison"][1]["selected"] is False


@pytest.mark.parametrize(
    "message",
    ["\x00A", "\x00\x00A", "\x00", ""]
)
def test_elgamal_preserves_leading_zero_bytes(message):
    keys = generate_elgamal_keys()
    ciphertext = elgamal_encrypt(
        message,
        keys["public_key"],
        keys["p"],
        keys["g"]
    )

    decrypted = elgamal_decrypt(
        *ciphertext,
        keys["private_key"],
        keys["p"]
    )

    assert decrypted == message


def test_linear_svm_uses_calibrated_probability():
    messages = [
        "team meeting schedule and project notes",
        "please review the weekly project report",
        "the team discussed next month's schedule",
        "meeting notes are ready for the project",
        "the report includes project planning details",
        "team members reviewed the schedule",
        "verify your bank account password immediately",
        "click this link to restore your suspended account",
        "urgent payment confirmation requires your password",
        "confirm your account details to avoid suspension",
        "click here now to verify your bank information",
        "your account is locked, reset your password today",
    ]
    labels = ["legitimate"] * 6 + ["phishing"] * 6
    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", build_models()["Linear SVM"])
    ])
    model.fit(messages, labels)

    result = predict_message(
        model,
        "urgent verify your bank account password"
    )

    assert 0.0 <= result["phishing_score"] <= 1.0
    assert result["explanation"]["phishing_indicators"]


@pytest.mark.parametrize("algorithm", ["aes", "chacha20"])
def test_authenticated_cipher_api_rejects_invalid_key_length(algorithm):
    response = client.post(
        f"/api/modern/{algorithm}/encrypt",
        json={
            "text": "CipherScope test",
            "key": base64.b64encode(b"short").decode("ascii"),
        },
    )

    assert response.status_code == 400


def _encrypt_authenticated_message(algorithm):
    key_response = client.post(
        f"/api/modern/{algorithm}/generate-key",
        json={},
    )
    assert key_response.status_code == 200
    key = key_response.json()["key"]

    encrypt_response = client.post(
        f"/api/modern/{algorithm}/encrypt",
        json={"text": "CipherScope authenticated test", "key": key},
    )
    assert encrypt_response.status_code == 200

    return key, encrypt_response.json()["encrypted_data"]


@pytest.mark.parametrize("algorithm", ["aes", "chacha20"])
def test_authenticated_cipher_api_rejects_wrong_key(algorithm):
    key, encrypted_data = _encrypt_authenticated_message(algorithm)
    wrong_key = bytes(
        value ^ 0xFF for value in base64.b64decode(key, validate=True)
    )

    response = client.post(
        f"/api/modern/{algorithm}/decrypt",
        json={
            "key": base64.b64encode(wrong_key).decode("ascii"),
            "encrypted_data": encrypted_data,
        },
    )

    assert response.status_code == 400


@pytest.mark.parametrize("algorithm", ["aes", "chacha20"])
def test_authenticated_cipher_api_rejects_modified_ciphertext(algorithm):
    key, encrypted_data = _encrypt_authenticated_message(algorithm)
    ciphertext = bytearray(
        base64.b64decode(encrypted_data["ciphertext"], validate=True)
    )
    ciphertext[-1] ^= 0x01
    encrypted_data["ciphertext"] = base64.b64encode(ciphertext).decode("ascii")

    response = client.post(
        f"/api/modern/{algorithm}/decrypt",
        json={"key": key, "encrypted_data": encrypted_data},
    )

    assert response.status_code == 400


@pytest.mark.parametrize(
    "url",
    [
        "not a url",
        "javascript:alert(1)",
        "ftp://example.com",
        "كلام عربي",
    ],
)
def test_url_api_rejects_non_http_or_malformed_urls(url):
    response = client.post("/api/security/url/analyze", json={"url": url})

    assert response.status_code == 400
    assert "URL" in response.json()["detail"]


def test_url_api_accepts_domain_with_port():
    response = client.post(
        "/api/security/url/analyze",
        json={"url": "example.com:8443/login"},
    )

    assert response.status_code == 200
    assert response.json()["registered_domain"] == "example.com"


def _patch_url_model(monkeypatch, prediction):
    class FixedModel:
        def predict(self, features):
            return [prediction]

        def predict_proba(self, features):
            return [[0.15, 0.85]] if prediction else [[0.85, 0.15]]

    sample_features = extract_url_features("https://example.com")
    artifact = {
        "model": FixedModel(),
        "model_name": "Test URL Model",
        "feature_columns": list(sample_features),
        "label_mapping": {0: "Legitimate", 1: "Phishing"},
    }
    monkeypatch.setattr(api, "get_cached_url_model", lambda: artifact)


def test_url_api_exposes_model_disagreement_for_recognized_provider(monkeypatch):
    _patch_url_model(monkeypatch, prediction=1)

    response = client.post(
        "/api/security/url/analyze",
        json={"url": "https://www.amazon.com/dp/B000"},
    )

    assert response.status_code == 200
    result = response.json()
    assert result["rule_based_label"] == "Low Risk"
    assert result["ml_prediction"] == "Phishing"
    assert result["assessment_status"] == "conflict"
    assert result["label"].startswith("Recognized domain")
    assert result["assessment_label"] == result["label"]


@pytest.mark.parametrize(
    "url",
    [
        "https://accounts.google.com.verify-user.tk/login",
        "https://paypa1.com/login",
        "https://xn--pypal-4ve.com",
    ],
)
def test_url_api_flags_deceptive_or_punycode_domains(monkeypatch, url):
    _patch_url_model(monkeypatch, prediction=0)

    response = client.post("/api/security/url/analyze", json={"url": url})

    assert response.status_code == 200
    result = response.json()
    assert result["assessment_status"] == "unsafe"
    assert result["label"] == "High Risk"
    assert result["reasons"]
    if "xn--" in url:
        assert result["signals_disagree"] is True


def test_phishing_endpoints_report_missing_dataset_without_local_path(monkeypatch, tmp_path):
    missing_dataset = Path(tmp_path) / "phishing_email.csv"
    monkeypatch.setattr(api.phishing_detector, "DATA_PATH", missing_dataset)

    health = client.get("/api/security/phishing/health")
    models = client.get("/api/security/phishing/models")
    analysis = client.post(
        "/api/security/phishing/analyze",
        json={"message": "A test message", "model": "Linear SVM"},
    )

    assert health.status_code == 200
    assert health.json()["available"] is False
    assert "phishing_email.csv" in health.json()["message"]
    for response in (models, analysis):
        assert response.status_code == 503
        assert "phishing_email.csv" in response.json()["detail"]
        assert str(tmp_path) not in response.text
