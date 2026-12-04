from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from time import sleep

import api


def test_concurrent_phishing_model_requests_train_once(monkeypatch):
    calls = 0
    calls_lock = Lock()
    result = ({"Linear SVM": object()}, object())

    def fake_train_and_evaluate():
        nonlocal calls
        with calls_lock:
            calls += 1
        sleep(0.05)
        return result

    monkeypatch.setattr(
        api.phishing_detector,
        "train_and_evaluate",
        fake_train_and_evaluate
    )
    api._get_cached_phishing_models.cache_clear()
    api._phishing_analysis_model_cache.clear()

    try:
        with ThreadPoolExecutor(max_workers=8) as executor:
            results = list(
                executor.map(
                    lambda _: api.get_cached_phishing_models(),
                    range(8)
                )
            )

        assert calls == 1
        assert all(
            cached_result[0]["Linear SVM"] is result[0]["Linear SVM"]
            and cached_result[1] is result[1]
            for cached_result in results
        )
    finally:
        api._get_cached_phishing_models.cache_clear()
        api._phishing_analysis_model_cache.clear()


def test_concurrent_analysis_trains_only_selected_model_once(monkeypatch):
    calls = []
    calls_lock = Lock()
    model = object()

    def fake_train_model_by_name(name):
        with calls_lock:
            calls.append(name)
        sleep(0.05)
        return model

    monkeypatch.setattr(
        api.phishing_detector,
        "train_model_by_name",
        fake_train_model_by_name
    )
    api._phishing_analysis_model_cache.clear()

    try:
        with ThreadPoolExecutor(max_workers=8) as executor:
            models = list(
                executor.map(
                    lambda _: api.get_cached_phishing_model("Linear SVM"),
                    range(8)
                )
            )

        assert calls == ["Linear SVM"]
        assert all(cached_model is model for cached_model in models)
    finally:
        api._phishing_analysis_model_cache.clear()


def test_benchmark_does_not_replace_analysis_model(monkeypatch):
    analysis_model = object()
    benchmark_model = object()
    results = object()
    api._get_cached_phishing_models.cache_clear()
    api._phishing_analysis_model_cache.clear()
    monkeypatch.setattr(
        api.phishing_detector,
        "train_model_by_name",
        lambda name: analysis_model
    )
    monkeypatch.setattr(
        api.phishing_detector,
        "train_and_evaluate",
        lambda: ({"Linear SVM": benchmark_model}, results)
    )

    try:
        first_analysis_model = api.get_cached_phishing_model("Linear SVM")
        benchmark_models, benchmark_results = api.get_cached_phishing_models()
        second_analysis_model = api.get_cached_phishing_model("Linear SVM")

        assert first_analysis_model is analysis_model
        assert benchmark_models["Linear SVM"] is benchmark_model
        assert benchmark_results is results
        assert second_analysis_model is analysis_model
    finally:
        api._get_cached_phishing_models.cache_clear()
        api._phishing_analysis_model_cache.clear()
