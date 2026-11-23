
import os
import base64
import hashlib

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError


# =====================================
# 1. PBKDF2 Password Hashing
# =====================================

def hash_password_pbkdf2(password):
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000,
        dklen=32
    )

    return {
        "algorithm": "PBKDF2-HMAC-SHA256",
        "salt": base64.b64encode(salt).decode("ascii"),
        "hash": base64.b64encode(password_hash).decode("ascii")
    }


def verify_password_pbkdf2(password, stored_data):
    try:
        salt = base64.b64decode(
            stored_data["salt"],
            validate=True
        )

        stored_hash = base64.b64decode(
            stored_data["hash"],
            validate=True
        )

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            600000,
            dklen=32
        )

        return (
            len(stored_hash) == len(new_hash)
            and __import__("hmac").compare_digest(
                new_hash,
                stored_hash
            )
        )

    except (ValueError, KeyError, TypeError):
        return False


# =====================================
# 2. Argon2id Password Hashing
# =====================================

argon2_hasher = PasswordHasher(
    time_cost=3,
    memory_cost=65536,
    parallelism=2,
    hash_len=32,
    salt_len=16
)


def hash_password_argon2(password):
    return argon2_hasher.hash(password)


def verify_password_argon2(password, stored_hash):
    try:
        return argon2_hasher.verify(
            stored_hash,
            password
        )

    except (VerifyMismatchError, VerificationError, ValueError):
        return False
