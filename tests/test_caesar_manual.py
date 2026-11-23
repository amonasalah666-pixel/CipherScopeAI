
from classical_crypto.caesar import caesar_encrypt, caesar_decrypt

message = "HELLO WORLD"
key = 3

encrypted = caesar_encrypt(message, key)
decrypted = caesar_decrypt(encrypted, key)

print("Original:", message)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

assert encrypted == "KHOOR ZRUOG"
assert decrypted == message

print("All tests passed!")
