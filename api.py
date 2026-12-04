import logging

from classical_crypto.frequency_analysis import frequency_analysis
from classical_crypto.brute_force import caesar_brute_force
from fastapi import FastAPI, HTTPException, Path
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from classical_crypto.caesar import caesar_encrypt, caesar_decrypt
from classical_crypto.multiplicative import multiplicative_encrypt, multiplicative_decrypt
from classical_crypto.vigenere import vigenere_encrypt, vigenere_decrypt
from classical_crypto.playfair import playfair_encrypt, playfair_decrypt
from classical_crypto.affine import affine_encrypt, affine_decrypt
from classical_crypto.hill import hill_encrypt, hill_decrypt
from classical_crypto.rail_fence import rail_fence_encrypt, rail_fence_decrypt
from classical_crypto.cryptanalysis import run_cryptanalysis

app = FastAPI(
    title="CipherScope AI API",
    description="Backend API for CipherScope AI Security Platform",
    version="1.0.0"
)
logger = logging.getLogger(__name__)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CaesarRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    shift: int
    operation: str




class AdditiveRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    key: int
    operation: str


class MultiplicativeRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    key: int
    operation: str


class VigenereRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    key: str = Field(..., min_length=1, max_length=100)
    operation: str



class PlayfairRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    key: str = Field(..., min_length=1, max_length=100)
    operation: str



class AffineRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    a: int
    b: int
    operation: str



class HillRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    key: list[int] = Field(..., min_length=4, max_length=4)
    operation: str



class RailFenceRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    rails: int
    operation: str

@app.get("/")
def home():
    return {
        "message": "CipherScope AI API is running",
        "status": "online"
    }


@app.post("/api/classical/caesar")
def caesar_operation(request: CaesarRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(
            status_code=400,
            detail="Operation must be encrypt or decrypt"
        )

    try:
        if request.operation == "encrypt":
            result = caesar_encrypt(request.text, request.shift)
        else:
            result = caesar_decrypt(request.text, request.shift)

        return {
            "algorithm": "Caesar Cipher",
            "operation": request.operation,
            "result": result
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/classical/additive")
def additive_operation(request: AdditiveRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(status_code=400, detail="Operation must be encrypt or decrypt")

    try:
        if request.operation == "encrypt":
            result = caesar_encrypt(request.text, request.key)
        else:
            result = caesar_decrypt(request.text, request.key)

        return {
            "algorithm": "Additive Cipher",
            "operation": request.operation,
            "result": result
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/classical/multiplicative")
def multiplicative_operation(request: MultiplicativeRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(status_code=400, detail="Operation must be encrypt or decrypt")

    try:
        if request.operation == "encrypt":
            result = multiplicative_encrypt(request.text, request.key)
        else:
            result = multiplicative_decrypt(request.text, request.key)

        return {
            "algorithm": "Multiplicative Cipher",
            "operation": request.operation,
            "result": result
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/classical/vigenere")
def vigenere_operation(request: VigenereRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(
            status_code=400,
            detail="Operation must be encrypt or decrypt"
        )
    try:
        if request.operation == "encrypt":
            result = vigenere_encrypt(request.text, request.key)
        else:
            result = vigenere_decrypt(request.text, request.key)

        return {
            "algorithm": "Vigenere Cipher",
            "operation": request.operation,
            "result": result
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/classical/playfair")
def playfair_operation(request: PlayfairRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(
            status_code=400,
            detail="Operation must be encrypt or decrypt"
        )

    try:
        if request.operation == "encrypt":
            result = playfair_encrypt(request.text, request.key)
        else:
            result = playfair_decrypt(request.text, request.key)

        return {
            "algorithm": "Playfair Cipher",
            "operation": request.operation,
            "result": result
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/classical/affine")
def affine_operation(request: AffineRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(
            status_code=400,
            detail="Operation must be encrypt or decrypt"
        )

    try:
        if request.operation == "encrypt":
            result = affine_encrypt(request.text, request.a, request.b)
        else:
            result = affine_decrypt(request.text, request.a, request.b)

        return {
            "algorithm": "Affine Cipher",
            "operation": request.operation,
            "result": result
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/classical/hill")
def hill_operation(request: HillRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(
            status_code=400,
            detail="Operation must be encrypt or decrypt"
        )

    try:
        if request.operation == "encrypt":
            result = hill_encrypt(request.text, request.key)
        else:
            result = hill_decrypt(request.text, request.key)

        return {
            "algorithm": "Hill Cipher",
            "operation": request.operation,
            "result": result
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/classical/rail-fence")
def rail_fence_operation(request: RailFenceRequest):
    if request.operation not in ["encrypt", "decrypt"]:
        raise HTTPException(
            status_code=400,
            detail="Operation must be encrypt or decrypt"
        )

    try:
        if request.operation == "encrypt":
            result = rail_fence_encrypt(request.text, request.rails)
        else:
            result = rail_fence_decrypt(request.text, request.rails)

        return {
            "algorithm": "Rail Fence Cipher",
            "operation": request.operation,
            "result": result
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


class BruteForceRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)


@app.post("/api/classical/brute-force")
def brute_force_operation(request: BruteForceRequest):
    try:
        return {
            "results": caesar_brute_force(request.text)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


class FrequencyAnalysisRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)


@app.post("/api/classical/frequency-analysis")
def frequency_analysis_operation(request: FrequencyAnalysisRequest):
    try:
        return {
            "frequencies": frequency_analysis(request.text)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
class CryptanalysisRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    algorithm: str = Field(..., min_length=1)


@app.post("/api/classical/cryptanalysis")
def cryptanalysis_operation(request: CryptanalysisRequest):
    try:
        return run_cryptanalysis(request.text, request.algorithm)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=500, detail="Cryptanalysis failed: " + str(error))

from modern_crypto import aes_crypto, chacha_crypto, des_crypto
import base64


class SymmetricEncryptRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    key: str = Field(..., min_length=1)


class SymmetricDecryptRequest(BaseModel):
    key: str = Field(..., min_length=1)
    encrypted_data: dict[str, str]


SYMMETRIC_ALGORITHMS = {
    "aes": aes_crypto,
    "chacha20": chacha_crypto,
    "des": des_crypto,
}


def get_symmetric_module(algorithm):
    module = SYMMETRIC_ALGORITHMS.get(algorithm.lower())
    if module is None:
        raise HTTPException(status_code=404, detail="Unsupported algorithm")
    return module


# RSA-OAEP API

from cryptography.hazmat.primitives import serialization
from modern_crypto import rsa_crypto


class RSAEncryptRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    public_key: str


class RSADecryptRequest(BaseModel):
    ciphertext: str
    private_key: str


@app.post("/api/modern/rsa/generate-keys")
def generate_rsa_key_pair():
    try:
        private_key, public_key = rsa_crypto.generate_rsa_keys()

        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )

        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        return {
            "algorithm": "RSA-OAEP",
            "private_key": private_pem.decode("utf-8"),
            "public_key": public_pem.decode("utf-8")
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/rsa/encrypt")
def rsa_encrypt(request: RSAEncryptRequest):
    try:
        public_key = serialization.load_pem_public_key(
            request.public_key.encode("utf-8")
        )

        ciphertext = rsa_crypto.encrypt_message(
            request.text,
            public_key
        )

        return {
            "algorithm": "RSA-OAEP",
            "ciphertext": base64.b64encode(ciphertext).decode("ascii")
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/rsa/decrypt")
def rsa_decrypt(request: RSADecryptRequest):
    try:
        private_key = serialization.load_pem_private_key(
            request.private_key.encode("utf-8"),
            password=None
        )

        ciphertext = base64.b64decode(
            request.ciphertext,
            validate=True
        )

        result = rsa_crypto.decrypt_message(
            ciphertext,
            private_key
        )

        return {
            "algorithm": "RSA-OAEP",
            "result": result
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))



# ElGamal API

from modern_crypto import elgamal_crypto


class ElGamalEncryptRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    public_key: str
    p: str
    g: str


class ElGamalDecryptRequest(BaseModel):
    c1: str
    c2: str
    private_key: str
    p: str


@app.post("/api/modern/elgamal/generate-keys")
def generate_elgamal_key_pair():
    try:
        keys = elgamal_crypto.generate_elgamal_keys()

        return {
            "algorithm": "ElGamal",
            "private_key": str(keys["private_key"]),
            "public_key": str(keys["public_key"]),
            "p": str(keys["p"]),
            "g": str(keys["g"])
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/elgamal/encrypt")
def elgamal_encrypt(request: ElGamalEncryptRequest):
    try:
        c1, c2 = elgamal_crypto.elgamal_encrypt(
            request.text,
            int(request.public_key),
            int(request.p),
            int(request.g)
        )

        return {
            "algorithm": "ElGamal",
            "c1": str(c1),
            "c2": str(c2)
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/elgamal/decrypt")
def elgamal_decrypt(request: ElGamalDecryptRequest):
    try:
        result = elgamal_crypto.elgamal_decrypt(
            int(request.c1),
            int(request.c2),
            int(request.private_key),
            int(request.p)
        )

        return {
            "algorithm": "ElGamal",
            "result": result
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))



@app.post("/api/modern/{algorithm}/generate-key")
def generate_symmetric_key(algorithm: str):
    try:
        module = get_symmetric_module(algorithm)
        key = module.generate_aes_key() if algorithm.lower() == "aes" else (
            module.generate_chacha_key() if algorithm.lower() == "chacha20"
            else module.generate_des_key()
        )
        return {
            "algorithm": algorithm.upper(),
            "key": base64.b64encode(key).decode("ascii")
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/{algorithm}/encrypt")
def symmetric_encrypt(algorithm: str, request: SymmetricEncryptRequest):
    try:
        module = get_symmetric_module(algorithm)
        key = base64.b64decode(request.key, validate=True)
        encrypted_data = module.encrypt_message(request.text, key)

        return {
            "algorithm": algorithm.upper(),
            "encrypted_data": encrypted_data
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/{algorithm}/decrypt")
def symmetric_decrypt(algorithm: str, request: SymmetricDecryptRequest):
    try:
        module = get_symmetric_module(algorithm)
        key = base64.b64decode(request.key, validate=True)
        result = module.decrypt_message(request.encrypted_data, key)

        return {
            "algorithm": algorithm.upper(),
            "result": result
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))

# ECDH API

from modern_crypto import ecdh_crypto


class ECDHGenerateRequest(BaseModel):
    pass


class ECDHDeriveRequest(BaseModel):
    private_key: str
    peer_public_key: str


@app.post("/api/modern/ecdh/generate-keys")
def generate_ecdh_key_pair():
    try:
        private_key, public_key = ecdh_crypto.generate_ecdh_keys()

        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )

        public_pem = ecdh_crypto.serialize_public_key(public_key)

        return {
            "algorithm": "ECDH-X25519",
            "private_key": private_pem.decode("utf-8"),
            "public_key": public_pem
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/ecdh/derive")
def derive_ecdh_shared_key(request: ECDHDeriveRequest):
    try:
        private_key = serialization.load_pem_private_key(
            request.private_key.encode("utf-8"),
            password=None
        )

        peer_public_key = serialization.load_pem_public_key(
            request.peer_public_key.encode("utf-8")
        )

        shared_key = ecdh_crypto.derive_shared_key(
            private_key,
            peer_public_key
        )

        return {
            "algorithm": "ECDH-X25519",
            "shared_key": base64.b64encode(shared_key).decode("ascii")
        }
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


# Digital Signatures API

from modern_crypto import digital_signature


SIGNATURE_ALGORITHMS = {
    "rsa": (
        digital_signature.generate_signature_keys,
        digital_signature.sign_message,
        digital_signature.verify_signature
    ),
    "ecdsa": (
        digital_signature.generate_ecdsa_keys,
        digital_signature.ecdsa_sign_message,
        digital_signature.ecdsa_verify_signature
    ),
    "ed25519": (
        digital_signature.generate_ed25519_keys,
        digital_signature.ed25519_sign_message,
        digital_signature.ed25519_verify_signature
    )
}


@app.post("/api/modern/signatures/{algorithm}/generate-keys")
def generate_signature_keys(algorithm: str):
    try:
        functions = SIGNATURE_ALGORITHMS.get(algorithm.lower())

        if functions is None:
            raise HTTPException(
                status_code=404,
                detail="Unsupported signature algorithm"
            )

        private_key, public_key = functions[0]()

        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )

        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        return {
            "algorithm": algorithm.upper(),
            "private_key": private_pem.decode("utf-8"),
            "public_key": public_pem.decode("utf-8")
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


class SignatureSignRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=10000)
    private_key: str


class SignatureVerifyRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=10000)
    signature: str
    public_key: str


@app.post("/api/modern/signatures/{algorithm}/sign")
def sign_message_api(algorithm: str, request: SignatureSignRequest):
    try:
        functions = SIGNATURE_ALGORITHMS.get(algorithm.lower())

        if functions is None:
            raise HTTPException(
                status_code=404,
                detail="Unsupported signature algorithm"
            )

        private_key = serialization.load_pem_private_key(
            request.private_key.encode("utf-8"),
            password=None
        )

        signature = functions[1](
            request.message,
            private_key
        )

        return {
            "algorithm": algorithm.upper(),
            "signature": base64.b64encode(signature).decode("ascii")
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/signatures/{algorithm}/verify")
def verify_signature_api(algorithm: str, request: SignatureVerifyRequest):
    try:
        functions = SIGNATURE_ALGORITHMS.get(algorithm.lower())

        if functions is None:
            raise HTTPException(
                status_code=404,
                detail="Unsupported signature algorithm"
            )

        public_key = serialization.load_pem_public_key(
            request.public_key.encode("utf-8")
        )

        signature = base64.b64decode(
            request.signature,
            validate=True
        )

        is_valid = functions[2](
            request.message,
            signature,
            public_key
        )

        return {
            "algorithm": algorithm.upper(),
            "valid": is_valid,
            "message": (
                "Signature is valid"
                if is_valid
                else "Signature is invalid"
            )
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


# SHA-256 Hashing API

from modern_crypto import hashing


class HashRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=100000)


@app.post("/api/modern/hash/sha256")
def calculate_sha256(request: HashRequest):
    try:
        result = hashing.sha256_hash(request.text)

        return {
            "algorithm": "SHA-256",
            "hash": result
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


# Password Security API

from modern_crypto import password_security


class PasswordHashRequest(BaseModel):
    password: str = Field(..., min_length=1, max_length=1024)
    algorithm: str = "argon2"


class PasswordVerifyRequest(BaseModel):
    password: str = Field(..., min_length=1, max_length=1024)
    algorithm: str = "argon2"
    stored_hash: str | None = None
    stored_data: dict | None = None


@app.post("/api/modern/password/hash")
def hash_password_api(request: PasswordHashRequest):
    try:
        algorithm = request.algorithm.lower()

        if algorithm == "pbkdf2":
            result = password_security.hash_password_pbkdf2(
                request.password
            )

            return {
                "algorithm": "PBKDF2",
                "stored_data": result
            }

        elif algorithm == "argon2":
            result = password_security.hash_password_argon2(
                request.password
            )

            return {
                "algorithm": "Argon2",
                "stored_hash": result
            }

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported password hashing algorithm"
            )

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/api/modern/password/verify")
def verify_password_api(request: PasswordVerifyRequest):
    try:
        algorithm = request.algorithm.lower()

        if algorithm == "pbkdf2":
            if request.stored_data is None:
                raise HTTPException(
                    status_code=400,
                    detail="PBKDF2 stored_data is required"
                )

            is_valid = password_security.verify_password_pbkdf2(
                request.password,
                request.stored_data
            )

        elif algorithm == "argon2":
            if not request.stored_hash:
                raise HTTPException(
                    status_code=400,
                    detail="Argon2 stored_hash is required"
                )

            is_valid = password_security.verify_password_argon2(
                request.password,
                request.stored_hash
            )

        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported password hashing algorithm"
            )

        return {
            "algorithm": algorithm.upper(),
            "valid": is_valid,
            "message": (
                "Password is correct"
                if is_valid
                else "Password is incorrect"
            )
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))

# AI Malicious URL Detection API
import joblib
import pandas as pd
from pathlib import Path as FilePath
from functools import lru_cache
from ai_security.url_detector import analyze_url
from ai_security.url_features import (
    RECOGNIZED_PROVIDER_DOMAINS,
    extract_url_features,
)
from ai_security.url_ml_detector import train_and_save


URL_MODEL_PATH = (
    FilePath(__file__).resolve().parent
    / "ai_security"
    / "models"
    / "url_detector.joblib"
)


@lru_cache(maxsize=1)
def get_cached_url_model():
    """Load the trained URL detection model once."""
    if not URL_MODEL_PATH.is_file():
        train_and_save()
    return joblib.load(URL_MODEL_PATH)


class URLAnalysisRequest(BaseModel):
    url: str = Field(..., min_length=1, max_length=2048)


@app.post("/api/security/url/analyze")
def analyze_url_api(request: URLAnalysisRequest):
    try:
        rule_result = analyze_url(request.url)
        features = extract_url_features(request.url)
        artifact = get_cached_url_model()
        model = artifact["model"]

        X = pd.DataFrame(
            [features],
            columns=artifact["feature_columns"]
        )

        prediction = int(model.predict(X)[0])
        probabilities = model.predict_proba(X)[0]

        ml_model_prediction = artifact["label_mapping"][prediction]
        is_recognized_provider = (
            rule_result["registered_domain"] in RECOGNIZED_PROVIDER_DOMAINS
        )
        rule_label = rule_result["label"]
        rule_flags_risk = rule_label in {"High Risk", "Suspicious"}
        model_flags_phishing = ml_model_prediction == "Phishing"
        signals_disagree = rule_flags_risk != model_flags_phishing
        if rule_flags_risk:
            assessment_label = rule_label
            assessment_status = "unsafe"
        elif ml_model_prediction == "Phishing":
            assessment_label = (
                "Recognized domain - verify page and redirects"
                if is_recognized_provider
                else "Conflicting signals - verify before proceeding"
            )
            assessment_status = "conflict"
        else:
            assessment_label = rule_label
            assessment_status = "safe"

        return {
            "success": True,
            "url": request.url,
            **rule_result,
            "label": assessment_label,
            "assessment_label": assessment_label,
            "assessment_status": assessment_status,
            "signals_disagree": signals_disagree,
            "rule_based_label": rule_label,
            "ml_prediction": ml_model_prediction,
            "ml_prediction_code": prediction,
            "ml_phishing_probability": round(
                float(probabilities[1]) * 100, 2
            ),
            "ml_legitimate_probability": round(
                float(probabilities[0]) * 100, 2
            ),
            "ml_model_name": artifact["model_name"],
            "features": features
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception:
        logger.exception("URL analysis failed")
        raise HTTPException(
            status_code=503,
            detail="URL analysis is temporarily unavailable. Check that the URL model is installed and try again."
        )

@app.get("/api/security/url/models")
def get_url_models_api():
    try:
        artifact = get_cached_url_model()
        metrics = artifact.get("metrics", {})

        comparison = []
        for name, values in metrics.items():
            comparison.append({
                "model": name,
                **{
                    metric: bool(value) if metric == "selected" else float(value)
                    for metric, value in values.items()
                }
            })

        return {
            "success": True,
            "best_model": artifact.get("model_name"),
            "split_strategy": artifact.get("split_strategy"),
            "selection_metric": artifact.get("selection_metric"),
            "test_metrics_are_final": artifact.get(
                "test_metrics_are_final",
                False
            ),
            "features_count": len(artifact.get("feature_columns", [])),
            "comparison": comparison
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

@app.get("/api/security/url/health")
def url_health_api():
    try:
        if not URL_MODEL_PATH.is_file():
            return {
                "success": True,
                "available": False,
                "message": "URL detection model not found"
            }

        artifact = get_cached_url_model()

        model_ready = (
            artifact.get("model") is not None
            and len(artifact.get("feature_columns", [])) == 15
            and bool(artifact.get("model_name"))
        )

        return {
            "success": True,
            "available": model_ready,
            "model_name": artifact.get("model_name"),
            "features_count": len(artifact.get("feature_columns", [])),
            "message": "URL detector is ready" if model_ready else "URL model is invalid"
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


# AI Phishing Detection API

from functools import lru_cache
from threading import Lock
from ai_security import phishing_detector


class PhishingAnalysisRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=50000)
    model: str = "Linear SVM"


@lru_cache(maxsize=1)
def _get_cached_phishing_models():
    return phishing_detector.train_and_evaluate()


_phishing_models_lock = Lock()
_phishing_analysis_model_cache = {}
PHISHING_DATASET_UNAVAILABLE = (
    "Phishing data is unavailable. Restore the provided "
    "ai_security/phishing_email.csv dataset and try again."
)


def get_cached_phishing_models():
    with _phishing_models_lock:
        return _get_cached_phishing_models()


def get_cached_phishing_model(name):
    with _phishing_models_lock:
        if name not in _phishing_analysis_model_cache:
            _phishing_analysis_model_cache[name] = (
                phishing_detector.train_model_by_name(name)
            )
        return _phishing_analysis_model_cache[name]


@app.get("/api/security/phishing/health")
def phishing_health_api():
    dataset_exists = phishing_detector.DATA_PATH.is_file()
    return {
        "success": True,
        "available": dataset_exists,
        "message": (
            "Phishing detector is ready"
            if dataset_exists
            else PHISHING_DATASET_UNAVAILABLE
        )
    }


@app.get("/api/security/phishing/models")
def get_phishing_models_api():
    try:
        if not phishing_detector.DATA_PATH.is_file():
            raise HTTPException(
                status_code=503,
                detail=PHISHING_DATASET_UNAVAILABLE
            )
        models, results = get_cached_phishing_models()

        return {
            "success": True,
            "available_models": list(models.keys()),
            "comparison": results.to_dict(orient="records")
        }

    except HTTPException:
        raise
    except Exception:
        logger.exception("Phishing model evaluation failed")
        raise HTTPException(
            status_code=503,
            detail="Phishing model evaluation is unavailable. Check the dataset and try again."
        )


@app.post("/api/security/phishing/analyze")
def analyze_phishing_api(request: PhishingAnalysisRequest):
    try:
        selected_model = request.model

        if selected_model not in phishing_detector.build_models():
            raise HTTPException(
                status_code=400,
                detail="Unsupported model. Choose Logistic Regression, Naive Bayes, or Linear SVM."
            )

        if not phishing_detector.DATA_PATH.is_file():
            raise HTTPException(
                status_code=503,
                detail=PHISHING_DATASET_UNAVAILABLE
            )

        analysis = phishing_detector.predict_message(
            get_cached_phishing_model(selected_model),
            request.message
        )

        return {
            "success": True,
            "model": selected_model,
            "analysis": analysis
        }

    except HTTPException:
        raise
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception:
        logger.exception("Phishing message analysis failed")
        raise HTTPException(
            status_code=503,
            detail="Phishing analysis is unavailable. Check the dataset and try again."
        )

