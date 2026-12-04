import os
import shutil
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient
from api import app

ROOT = Path(__file__).resolve().parent.parent
results = []
quality_results = []

def assert_test_result(value):
    if value is False:
        raise AssertionError("Test condition returned False")
    if isinstance(value, (tuple, list)):
        for item in value:
            assert_test_result(item)

def test(name, fn):
    try:
        outcome = fn()
        assert_test_result(outcome)
        results.append(("PASS", name, ""))
        print(f"[PASS] {name}")
    except Exception as e:
        results.append(("FAIL", name, str(e)))
        print(f"[FAIL] {name}: {e}")

def quality_check(name, fn):
    try:
        fn()
        quality_results.append(("PASS", name, ""))
        print(f"[PASS] {name}")
    except Exception as e:
        quality_results.append(("FAIL", name, str(e)))
        print(f"[FAIL] {name}: {e}")

def request_ok(response, status=200):
    assert response.status_code == status, (
        f"Expected HTTP {status}, got {response.status_code}: "
        f"{response.text[:500]}"
    )
    return response.json()

client = TestClient(app)

print("\n========== CIPHERSCOPE AI FULL SYSTEM AUDIT ==========\n")

# 1. Application and API
test("Backend root endpoint",
     lambda: request_ok(client.get("/")))

test("OpenAPI schema",
     lambda: (_ for _ in ()).throw(
         AssertionError("OpenAPI schema unavailable")
     ) if client.get("/openapi.json").status_code != 200 else None)

def compatibility_asgi_entry_point():
    from app import app as compatibility_app
    assert compatibility_app is app

test("Compatibility ASGI entry point", compatibility_asgi_entry_point)

# 2. Classical cryptography
def classical(path, payload):
    return request_ok(client.post(path, json=payload))["result"]

test("Caesar encrypt/decrypt", lambda: (
    lambda c: (
        c == "KHOOR ZRUOG",
        classical("/api/classical/caesar", {
            "text": c, "shift": 3, "operation": "decrypt"
        }) == "HELLO WORLD"
    )
)(classical("/api/classical/caesar", {
    "text": "HELLO WORLD", "shift": 3, "operation": "encrypt"
})))

test("Additive encrypt/decrypt", lambda: (
    lambda c: classical("/api/classical/additive", {
        "text": c, "key": 3, "operation": "decrypt"
    }) == "HELLO WORLD"
)(classical("/api/classical/additive", {
    "text": "HELLO WORLD", "key": 3, "operation": "encrypt"
})))

test("Multiplicative encrypt/decrypt", lambda: (
    lambda c: classical("/api/classical/multiplicative", {
        "text": c, "key": 5, "operation": "decrypt"
    }) == "HELLO WORLD"
)(classical("/api/classical/multiplicative", {
    "text": "HELLO WORLD", "key": 5, "operation": "encrypt"
})))

test("Vigenere encrypt/decrypt", lambda: (
    lambda c: classical("/api/classical/vigenere", {
        "text": c, "key": "LEMON", "operation": "decrypt"
    }) == "ATTACK AT DAWN"
)(classical("/api/classical/vigenere", {
    "text": "ATTACK AT DAWN", "key": "LEMON", "operation": "encrypt"
})))

test("Playfair encrypt/decrypt", lambda: (
    lambda c: bool(classical("/api/classical/playfair", {
        "text": c, "key": "MONARCHY", "operation": "decrypt"
    }))
)(classical("/api/classical/playfair", {
    "text": "INSTRUMENT", "key": "MONARCHY", "operation": "encrypt"
})))

test("Affine encrypt/decrypt", lambda: (
    lambda c: classical("/api/classical/affine", {
        "text": c, "a": 5, "b": 8, "operation": "decrypt"
    }) == "HELLO WORLD"
)(classical("/api/classical/affine", {
    "text": "HELLO WORLD", "a": 5, "b": 8, "operation": "encrypt"
})))

test("Hill encrypt/decrypt", lambda: (
    lambda c: classical("/api/classical/hill", {
        "text": c, "key": [3, 3, 2, 5], "operation": "decrypt"
    }) == "HELP"
)(classical("/api/classical/hill", {
    "text": "HELP", "key": [3, 3, 2, 5], "operation": "encrypt"
})))

test("Rail Fence encrypt/decrypt", lambda: (
    lambda c: classical("/api/classical/rail-fence", {
        "text": c, "rails": 3, "operation": "decrypt"
    }) == "WEAREDISCOVERED"
)(classical("/api/classical/rail-fence", {
    "text": "WEAREDISCOVERED", "rails": 3, "operation": "encrypt"
})))

test("Caesar brute force", lambda: (
    lambda d: isinstance(d.get("results"), list) and len(d["results"]) > 0
)(request_ok(client.post("/api/classical/brute-force",
                         json={"text": "KHOOR"}))))

test("Frequency analysis", lambda: (
    lambda d: isinstance(d.get("frequencies"), dict)
)(request_ok(client.post("/api/classical/frequency-analysis",
                         json={"text": "HELLO WORLD"}))))

# 3. Symmetric cryptography
def symmetric_test(algorithm):
    key_data = request_ok(client.post(
        f"/api/modern/{algorithm}/generate-key", json={}
    ))
    key = key_data["key"]

    encrypted = request_ok(client.post(
        f"/api/modern/{algorithm}/encrypt",
        json={"text": "CipherScope AI integration test", "key": key}
    ))

    decrypted = request_ok(client.post(
        f"/api/modern/{algorithm}/decrypt",
        json={"encrypted_data": encrypted["encrypted_data"], "key": key}
    ))

    assert decrypted["result"] == "CipherScope AI integration test"

for algorithm in ["aes", "chacha20", "des"]:
    test(f"{algorithm.upper()} API encrypt/decrypt",
         lambda a=algorithm: symmetric_test(a))

# 4. RSA
def rsa_test():
    keys = request_ok(client.post("/api/modern/rsa/generate-keys", json={}))
    encrypted = request_ok(client.post("/api/modern/rsa/encrypt", json={
        "text": "CipherScope RSA test",
        "public_key": keys["public_key"]
    }))
    decrypted = request_ok(client.post("/api/modern/rsa/decrypt", json={
        "ciphertext": encrypted["ciphertext"],
        "private_key": keys["private_key"]
    }))
    assert decrypted["result"] == "CipherScope RSA test"

test("RSA key generation/encrypt/decrypt", rsa_test)

# 5. ElGamal
def elgamal_test():
    keys = request_ok(client.post(
        "/api/modern/elgamal/generate-keys", json={}
    ))
    encrypted = request_ok(client.post("/api/modern/elgamal/encrypt", json={
        "text": "HELLO",
        "public_key": keys["public_key"],
        "p": keys["p"],
        "g": keys["g"]
    }))
    decrypted = request_ok(client.post("/api/modern/elgamal/decrypt", json={
        "c1": encrypted["c1"],
        "c2": encrypted["c2"],
        "private_key": keys["private_key"],
        "p": keys["p"]
    }))
    assert decrypted["result"] == "HELLO"

test("ElGamal educational encrypt/decrypt", elgamal_test)

# 6. ECDH
def ecdh_test():
    a = request_ok(client.post("/api/modern/ecdh/generate-keys", json={}))
    b = request_ok(client.post("/api/modern/ecdh/generate-keys", json={}))

    ka = request_ok(client.post("/api/modern/ecdh/derive", json={
        "private_key": a["private_key"],
        "peer_public_key": b["public_key"]
    }))["shared_key"]

    kb = request_ok(client.post("/api/modern/ecdh/derive", json={
        "private_key": b["private_key"],
        "peer_public_key": a["public_key"]
    }))["shared_key"]

    assert ka == kb

test("ECDH shared key agreement", ecdh_test)

# 7. Digital signatures
def signature_test(algorithm):
    keys = request_ok(client.post(
        f"/api/modern/signatures/{algorithm}/generate-keys", json={}
    ))
    signed = request_ok(client.post(
        f"/api/modern/signatures/{algorithm}/sign",
        json={
            "message": "CipherScope signature test",
            "private_key": keys["private_key"]
        }
    ))
    verified = request_ok(client.post(
        f"/api/modern/signatures/{algorithm}/verify",
        json={
            "message": "CipherScope signature test",
            "signature": signed["signature"],
            "public_key": keys["public_key"]
        }
    ))
    assert verified["valid"] is True

    tampered = request_ok(client.post(
        f"/api/modern/signatures/{algorithm}/verify",
        json={
            "message": "Modified message",
            "signature": signed["signature"],
            "public_key": keys["public_key"]
        }
    ))
    assert tampered["valid"] is False

for algorithm in ["rsa", "ecdsa", "ed25519"]:
    test(f"{algorithm.upper()} digital signature",
         lambda a=algorithm: signature_test(a))

# 8. Hashing and password security
test("SHA-256 API", lambda: (
    lambda d: len(d["hash"]) == 64
)(request_ok(client.post("/api/modern/hash/sha256",
                         json={"text": "CipherScope"}))))

def password_test(algorithm):
    hashed = request_ok(client.post("/api/modern/password/hash", json={
        "password": "StrongTestPassword!2026",
        "algorithm": algorithm
    }))

    field = "stored_data" if algorithm == "pbkdf2" else "stored_hash"
    verified = request_ok(client.post("/api/modern/password/verify", json={
        "password": "StrongTestPassword!2026",
        "algorithm": algorithm,
        field: hashed[field]
    }))
    assert verified["valid"] is True

    wrong = request_ok(client.post("/api/modern/password/verify", json={
        "password": "WrongPassword",
        "algorithm": algorithm,
        field: hashed[field]
    }))
    assert wrong["valid"] is False

for algorithm in ["argon2", "pbkdf2"]:
    test(f"{algorithm.upper()} password hash/verify",
         lambda a=algorithm: password_test(a))

# 9. URL detection
test("URL detector health", lambda: (
    lambda d: d.get("success") and d.get("available")
)(request_ok(client.get("/api/security/url/health"))))

def url_test(url):
    data = request_ok(client.post("/api/security/url/analyze",
                                  json={"url": url}))
    assert data.get("success") is True
    assert data.get("ml_prediction") in ["Phishing", "Legitimate"]
    assert 0 <= data["ml_phishing_probability"] <= 100
    assert isinstance(data.get("features"), dict)

test("URL ML analysis - known legitimate domain",
     lambda: url_test("https://github.com"))

test("URL ML analysis - suspicious example URL",
     lambda: url_test("https://paypal-security-update.example.com/account/login"))

# 10. Email phishing detection
test("Email phishing health", lambda: (
    lambda d: d.get("success") and d.get("available")
)(request_ok(client.get("/api/security/phishing/health"))))

def phishing_models_test():
    data = request_ok(client.get("/api/security/phishing/models"))
    names = data["available_models"]
    assert all(x in names for x in [
        "Logistic Regression", "Naive Bayes", "Linear SVM"
    ])

test("Email phishing model availability", phishing_models_test)

def phishing_test(model):
    data = request_ok(client.post("/api/security/phishing/analyze", json={
        "message": "Your account is suspended. Verify your password immediately using this link.",
        "model": model
    }))
    assert data.get("success") is True
    assert isinstance(data.get("analysis"), dict)

for model in ["Logistic Regression", "Naive Bayes", "Linear SVM"]:
    test(f"Email phishing analysis - {model}",
         lambda m=model: phishing_test(m))

# 11. Invalid input handling
test("Reject invalid Caesar operation", lambda: request_ok(
    client.post("/api/classical/caesar", json={
        "text": "HELLO", "shift": 3, "operation": "invalid"
    }), 400
))

test("Reject unsupported signature algorithm", lambda: request_ok(
    client.post("/api/modern/signatures/unknown/generate-keys", json={}),
    404
))

test("Reject unsupported password algorithm", lambda: request_ok(
    client.post("/api/modern/password/hash", json={
        "password": "test", "algorithm": "unknown"
    }), 400
))

test("Reject empty URL", lambda: request_ok(
    client.post("/api/security/url/analyze", json={"url": ""}), 422
))

# 12. Frontend production build
def frontend_build():
    frontend = ROOT / "frontend"
    npm = shutil.which("npm") or shutil.which("npm.cmd")
    if npm is None:
        raise RuntimeError(
            "npm was not found. Install Node.js and ensure npm is on PATH."
        )

    result = subprocess.run(
        [npm, "run", "build"],
        cwd=str(frontend),
        capture_output=True,
        text=True,
        timeout=180
    )
    print(result.stdout)
    if result.returncode != 0:
        raise RuntimeError(result.stderr[-3000:] or "Frontend build failed")

quality_check("Frontend production build", frontend_build)

# 13. Final report
passed = sum(1 for x in results if x[0] == "PASS")
failed = sum(1 for x in results if x[0] == "FAIL")
quality_passed = sum(1 for x in quality_results if x[0] == "PASS")
quality_failed = sum(1 for x in quality_results if x[0] == "FAIL")

report_dir = ROOT / "reports"
report_dir.mkdir(exist_ok=True)
report_path = report_dir / "full_system_audit.txt"

with report_path.open("w", encoding="utf-8") as f:
    f.write("CIPHERSCOPE AI - FULL SYSTEM AUDIT\n")
    f.write("=" * 55 + "\n")
    for status, name, detail in results:
        f.write(f"[{status}] {name}\n")
        if detail:
            f.write(f"       {detail}\n")
    f.write("\nQUALITY CHECKS\n")
    for status, name, detail in quality_results:
        f.write(f"[{status}] {name}\n")
        if detail:
            f.write(f"       {detail}\n")
    f.write("\n")
    f.write(f"TESTS PASSED: {passed}\nTESTS FAILED: {failed}\n")
    f.write(f"TEST TOTAL: {len(results)}\n")
    f.write(
        f"QUALITY CHECKS PASSED: {quality_passed}\n"
        f"QUALITY CHECKS FAILED: {quality_failed}\n"
    )

print("\n========== FINAL AUDIT SUMMARY ==========")
print(f"PASSED : {passed}")
print(f"FAILED : {failed}")
print(f"TOTAL  : {len(results)}")
print(f"QUALITY CHECKS PASSED : {quality_passed}")
print(f"QUALITY CHECKS FAILED : {quality_failed}")
print(f"REPORT : {report_path}")

if failed or quality_failed:
    print("\nSome tests failed. Do not ignore them; inspect the details above.")
    sys.exit(1)
else:
    print("\nALL AUTOMATED AUDIT CHECKS PASSED.")
