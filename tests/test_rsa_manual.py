
from modern_crypto.rsa_crypto import (
    generate_rsa_keys,
    encrypt_message,
    decrypt_message,
)

message = "CipherScope AI - RSA Test"

private_key, public_key = generate_rsa_keys()

ciphertext = encrypt_message(message, public_key)
plaintext = decrypt_message(ciphertext, private_key)

print("Original:", message)
print("Decrypted:", plaintext)

assert plaintext == message
assert ciphertext != message.encode("utf-8")

print("All RSA tests passed!")
