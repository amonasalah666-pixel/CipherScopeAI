
import os
import base64

from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305


def generate_chacha_key():
    return ChaCha20Poly1305.generate_key()


def encrypt_message(message, key):
    if len(key) != 32:
        raise ValueError("ChaCha20-Poly1305 key must be 32 bytes.")

    cipher = ChaCha20Poly1305(key)

    nonce = os.urandom(12)

    ciphertext = cipher.encrypt(
        nonce,
        message.encode("utf-8"),
        None
    )

    return {
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii")
    }


def decrypt_message(encrypted_data, key):
    if len(key) != 32:
        raise ValueError("ChaCha20-Poly1305 key must be 32 bytes.")

    cipher = ChaCha20Poly1305(key)

    nonce = base64.b64decode(
        encrypted_data["nonce"],
        validate=True
    )

    ciphertext = base64.b64decode(
        encrypted_data["ciphertext"],
        validate=True
    )

    return cipher.decrypt(
        nonce,
        ciphertext,
        None
    ).decode("utf-8")
