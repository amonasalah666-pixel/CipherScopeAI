from classical_crypto.frequency_analysis import frequency_analysis
from classical_crypto.brute_force import caesar_brute_force
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from classical_crypto.caesar import caesar_encrypt, caesar_decrypt
from classical_crypto.vigenere import vigenere_encrypt, vigenere_decrypt
from classical_crypto.playfair import playfair_encrypt, playfair_decrypt
from classical_crypto.affine import affine_encrypt, affine_decrypt
from classical_crypto.hill import hill_encrypt, hill_decrypt
from classical_crypto.rail_fence import rail_fence_encrypt, rail_fence_decrypt

app = FastAPI(
    title="CipherScope AI API",
    description="Backend API for CipherScope AI Security Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CaesarRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    shift: int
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
    stored_hash: str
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

from ai_security.url_detector import analyze_url


class URLAnalysisRequest(BaseModel):
    url: str = Field(..., min_length=1, max_length=2048)


@app.post("/api/security/url/analyze")
def analyze_url_api(request: URLAnalysisRequest):
    try:
        result = analyze_url(request.url)

        return {
            "success": True,
            "url": request.url,
            **result
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


# AI Phishing Detection API

from functools import lru_cache
from ai_security import phishing_detector


class PhishingAnalysisRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=50000)
    model: str = "Linear SVM"


@lru_cache(maxsize=1)
def get_cached_phishing_models():
    return phishing_detector.train_and_evaluate()


@app.get("/api/security/phishing/health")
def phishing_health_api():
    try:
        dataset_exists = phishing_detector.DATA_PATH.is_file()
        return {
            "success": True,
            "available": dataset_exists,
            "message": "Phishing detector is ready" if dataset_exists else "Dataset not found"
        }
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.get("/api/security/phishing/models")
def get_phishing_models_api():
    try:
        models, results = get_cached_phishing_models()

        return {
            "success": True,
            "available_models": list(models.keys()),
            "comparison": results.to_dict(orient="records")
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.post("/api/security/phishing/analyze")
def analyze_phishing_api(request: PhishingAnalysisRequest):
    try:
        models, results = get_cached_phishing_models()

        selected_model = request.model

        if selected_model not in models:
            raise HTTPException(
                status_code=400,
                detail="Unsupported model. Choose Logistic Regression, Naive Bayes, or Linear SVM."
            )

        analysis = phishing_detector.predict_message(
            models[selected_model],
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
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

