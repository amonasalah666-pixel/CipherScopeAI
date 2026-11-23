
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import (
    padding,
    rsa,
    ec,
    ed25519,
)
from cryptography.exceptions import InvalidSignature


# =====================================
# 1. RSA Digital Signature
# =====================================

def generate_signature_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    return private_key, private_key.public_key()


def sign_message(message, private_key):
    return private_key.sign(
        message.encode("utf-8"),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH,
        ),
        hashes.SHA256(),
    )


def verify_signature(message, signature, public_key):
    try:
        public_key.verify(
            signature,
            message.encode("utf-8"),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )
        return True
    except (InvalidSignature, ValueError, TypeError):
        return False


# =====================================
# 2. ECDSA Digital Signature
# =====================================

def generate_ecdsa_keys():
    private_key = ec.generate_private_key(
        ec.SECP256R1()
    )
    return private_key, private_key.public_key()


def ecdsa_sign_message(message, private_key):
    return private_key.sign(
        message.encode("utf-8"),
        ec.ECDSA(hashes.SHA256())
    )


def ecdsa_verify_signature(message, signature, public_key):
    try:
        public_key.verify(
            signature,
            message.encode("utf-8"),
            ec.ECDSA(hashes.SHA256())
        )
        return True
    except (InvalidSignature, ValueError, TypeError):
        return False


# =====================================
# 3. Ed25519 Digital Signature
# =====================================

def generate_ed25519_keys():
    private_key = ed25519.Ed25519PrivateKey.generate()
    return private_key, private_key.public_key()


def ed25519_sign_message(message, private_key):
    return private_key.sign(
        message.encode("utf-8")
    )


def ed25519_verify_signature(message, signature, public_key):
    try:
        public_key.verify(
            signature,
            message.encode("utf-8")
        )
        return True
    except (InvalidSignature, ValueError, TypeError):
        return False

