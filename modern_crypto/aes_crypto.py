
import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def generate_aes_key():
    """Generate a secure random 256-bit AES key."""
    return AESGCM.generate_key(bit_length=256)


def encrypt_message(message, key):
    """Encrypt a UTF-8 message using AES-GCM."""
    if len(key) not in (16, 24, 32):
        raise ValueError("AES key must be 16, 24, or 32 bytes long.")

    nonce = os.urandom(12)
    aesgcm = AESGCM(key)

    ciphertext = aesgcm.encrypt(
        nonce,
        message.encode("utf-8"),
        None
    )

    return {
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
    }


def decrypt_message(encrypted_data, key):
    """Decrypt and authenticate an AES-GCM message."""
    nonce = base64.b64decode(encrypted_data["nonce"])
    ciphertext = base64.b64decode(encrypted_data["ciphertext"])

    aesgcm = AESGCM(key)

    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    return plaintext.decode("utf-8")
