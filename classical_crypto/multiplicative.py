from math import gcd


def mod_inverse(a, m=26):
    a %= m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise ValueError("Invalid key: no modular inverse exists.")


def validate_key(a):
    if gcd(a, 26) != 1:
        raise ValueError(
            "Invalid multiplicative key. Choose a number coprime with 26."
        )


def multiplicative_encrypt(text, a):
    validate_key(a)
    result = ""

    for char in text:
        if char.isalpha() and char.isascii():
            base = ord("A") if char.isupper() else ord("a")
            x = ord(char) - base
            result += chr(((a * x) % 26) + base)
        else:
            result += char

    return result


def multiplicative_decrypt(text, a):
    validate_key(a)
    inverse_a = mod_inverse(a)
    result = ""

    for char in text:
        if char.isalpha() and char.isascii():
            base = ord("A") if char.isupper() else ord("a")
            y = ord(char) - base
            result += chr(((inverse_a * y) % 26) + base)
        else:
            result += char

    return result
