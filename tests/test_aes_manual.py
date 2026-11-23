
from cryptography.exceptions import InvalidTag
from modern_crypto.aes_crypto import (
    generate_aes_key,
    encrypt_message,
    decrypt_message,
)

message = "CipherScope AI - Hello World!"
key = generate_aes_key()

encrypted = encrypt_message(message, key)
decrypted = decrypt_message(encrypted, key)

print("Original:", message)
print("Encrypted:", encrypted["ciphertext"])
print("Decrypted:", decrypted)

assert decrypted == message

# Test that modifying ciphertext is detected.
tampered = encrypted.copy()
tampered["ciphertext"] = (
    ("A" if encrypted["ciphertext"][0] != "A" else "B")
    + encrypted["ciphertext"][1:]
)

try:
    decrypt_message(tampered, key)
except (InvalidTag, ValueError):
    print("Tampering detected successfully!")
else:
    raise AssertionError("Tampered ciphertext was accepted.")

print("All AES tests passed!")
