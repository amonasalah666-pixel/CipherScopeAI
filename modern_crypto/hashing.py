
import hashlib


def sha256_hash(message):
    """Return the SHA-256 hash of a message as hexadecimal text."""
    return hashlib.sha256(message.encode("utf-8")).hexdigest()
