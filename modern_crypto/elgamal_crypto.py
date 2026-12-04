import secrets


# =====================================
# ElGamal Key Generation
# =====================================

def generate_elgamal_keys():

    # Educational prime modulus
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

    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    # Encode original message
    message_bytes = message.encode("utf-8")

    # Add marker to preserve leading zero bytes
    message_bytes = b"\x01" + message_bytes

    # Convert message into an integer
    message_int = int.from_bytes(message_bytes, "big")

    if message_int >= p:
        raise ValueError("Message is too long for this ElGamal key.")

    if not 1 < public_key < p:
        raise ValueError("Invalid public key.")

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

    if not 1 <= c1 < p:
        raise ValueError("Invalid ciphertext component c1.")

    if not 0 <= c2 < p:
        raise ValueError("Invalid ciphertext component c2.")

    # Calculate shared secret
    shared_secret = pow(c1, private_key, p)

    if shared_secret == 0:
        raise ValueError("Invalid shared secret.")

    # Calculate modular inverse
    shared_secret_inverse = pow(shared_secret, -1, p)

    # Recover original message integer
    message_int = (c2 * shared_secret_inverse) % p

    # Convert integer back to bytes
    byte_length = (message_int.bit_length() + 7) // 8

    message_bytes = message_int.to_bytes(byte_length, "big")

    # Verify marker
    if not message_bytes.startswith(b"\x01"):
        raise ValueError("Invalid ciphertext or incorrect private key.")

    # Remove marker
    original_bytes = message_bytes[1:]

    try:
        return original_bytes.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("Decrypted data is not valid UTF-8.")
