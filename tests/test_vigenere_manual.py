
from classical_crypto.vigenere import (
    vigenere_encrypt,
    vigenere_decrypt,
)

message = "ATTACK AT DAWN"
key = "LEMON"

encrypted = vigenere_encrypt(message, key)
decrypted = vigenere_decrypt(encrypted, key)

print("Original:", message)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

assert encrypted == "LXFOPV EF RNHR"
assert decrypted == message

print("All tests passed!")

