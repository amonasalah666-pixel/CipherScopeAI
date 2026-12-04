"""
Educational DES-CBC implementation only.
DES is obsolete and must not be used for real-world security.
CBC mode does not provide authenticated encryption.
Use modern authenticated encryption such as AES-GCM instead.
"""

import os
import base64

from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad


def generate_des_key():
    """Generate a random 8-byte DES key."""
    return os.urandom(8)


def encrypt_message(message, key):
    """Encrypt a UTF-8 message using DES-CBC."""
    if len(key) != 8:
        raise ValueError("DES key must be exactly 8 bytes long.")

    iv = os.urandom(8)
    cipher = DES.new(key, DES.MODE_CBC, iv)

    padded_message = pad(message.encode("utf-8"), DES.block_size)
    ciphertext = cipher.encrypt(padded_message)

    return {
        "iv": base64.b64encode(iv).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii"),
    }


def decrypt_message(encrypted_data, key):
    """Decrypt a DES-CBC encrypted message."""
    if len(key) != 8:
        raise ValueError("DES key must be exactly 8 bytes long.")

    iv = base64.b64decode(encrypted_data["iv"], validate=True)
    ciphertext = base64.b64decode(
        encrypted_data["ciphertext"], validate=True
    )

    if len(iv) != 8 or not ciphertext or len(ciphertext) % 8 != 0:
        raise ValueError("Invalid DES encrypted data.")

    cipher = DES.new(key, DES.MODE_CBC, iv)
    padded_plaintext = cipher.decrypt(ciphertext)
    plaintext = unpad(padded_plaintext, DES.block_size)

    return plaintext.decode("utf-8")
