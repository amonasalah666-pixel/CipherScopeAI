
from modern_crypto.hashing import sha256_hash
from modern_crypto.digital_signature import (
    generate_signature_keys,
    sign_message,
    verify_signature,
)

message = "CipherScope AI"

# Test SHA-256
digest = sha256_hash(message)
print("SHA-256:", digest)

assert digest == sha256_hash(message)
assert digest != sha256_hash("Modified message")

# Test digital signature
private_key, public_key = generate_signature_keys()
signature = sign_message(message, private_key)

assert verify_signature(message, signature, public_key)
assert not verify_signature("Modified message", signature, public_key)

print("Hashing tests passed!")
print("Digital signature tests passed!")
