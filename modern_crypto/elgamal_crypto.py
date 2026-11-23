import secrets
import hashlib


# =====================================
# ElGamal Key Generation
# =====================================

def generate_elgamal_keys():

    # Large prime number
    p = 2**256 - 189

    # Generator
    g = 2

    # Private key
    private_key = secrets.randbelow(p - 2) + 1

    # Public key
    public_key = pow(g, private_key, p)

    return {
        "private_key": private_key,
        "public_key": public_key,
        "p": p,
        "g": g
    }


# =====================================
# ElGamal Encryption
# =====================================

def elgamal_encrypt(message, public_key, p, g):

    message_bytes = message.encode("utf-8")

    # Convert message into an integer
    message_int = int.from_bytes(message_bytes, "big")

    if message_int >= p:
        raise ValueError("Message is too long for this ElGamal key.")

    # Random ephemeral key
    k = secrets.randbelow(p - 2) + 1

    # Calculate c1
    c1 = pow(g, k, p)

    # Calculate shared secret
    shared_secret = pow(public_key, k, p)

    # Calculate c2
    c2 = (message_int * shared_secret) % p

    return c1, c2


# =====================================
# ElGamal Decryption
# =====================================

def elgamal_decrypt(c1, c2, private_key, p):

    # Calculate shared secret
    shared_secret = pow(c1, private_key, p)

    # Calculate modular inverse
    shared_secret_inverse = pow(shared_secret, -1, p)

    # Recover original message integer
    message_int = (c2 * shared_secret_inverse) % p

    # Convert integer back to bytes
    byte_length = (message_int.bit_length() + 7) // 8

    message_bytes = message_int.to_bytes(byte_length, "big")

    return message_bytes.decode("utf-8")