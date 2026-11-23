from math import gcd


def mod_inverse(a, m=26):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x

    raise ValueError("Invalid key: a has no modular inverse.")


def validate_key(a):
    if gcd(a, 26) != 1:
        raise ValueError(
            "Invalid key. Choose a value coprime with 26."
        )


def affine_encrypt(text, a, b):
    validate_key(a)

    result = ""

    for char in text:
        if char.isalpha() and char.isascii():
            base = ord("A") if char.isupper() else ord("a")
            x = ord(char) - base

            encrypted = (a * x + b) % 26
            result += chr(encrypted + base)

        else:
            result += char

    return result


def affine_decrypt(text, a, b):
    validate_key(a)

    inverse_a = mod_inverse(a)
    result = ""

    for char in text:
        if char.isalpha() and char.isascii():
            base = ord("A") if char.isupper() else ord("a")
            y = ord(char) - base

            decrypted = (inverse_a * (y - b)) % 26
            result += chr(decrypted + base)

        else:
            result += char

    return result