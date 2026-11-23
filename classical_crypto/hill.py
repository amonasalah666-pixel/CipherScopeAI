from math import gcd


def mod_inverse(number, modulus=26):
    for i in range(1, modulus):
        if (number * i) % modulus == 1:
            return i

    raise ValueError("Key matrix has no inverse modulo 26.")


def validate_key(key):
    if len(key) != 4:
        raise ValueError("Key must contain exactly 4 numbers.")

    a, b, c, d = key

    determinant = (a * d - b * c) % 26

    if gcd(determinant, 26) != 1:
        raise ValueError(
            "Invalid key. Determinant must be coprime with 26."
        )


def hill_encrypt(text, key):
    validate_key(key)

    text = "".join(
        char for char in text.upper()
        if char.isalpha()
    )

    if len(text) % 2 != 0:
        text += "X"

    a, b, c, d = key
    result = ""

    for i in range(0, len(text), 2):
        x = ord(text[i]) - ord("A")
        y = ord(text[i + 1]) - ord("A")

        first = (a * x + b * y) % 26
        second = (c * x + d * y) % 26

        result += chr(first + 65)
        result += chr(second + 65)

    return result


def hill_decrypt(text, key):
    validate_key(key)

    text = "".join(
        char for char in text.upper()
        if char.isalpha()
    )

    if len(text) % 2 != 0:
        raise ValueError("Ciphertext length must be even.")

    a, b, c, d = key

    determinant = (a * d - b * c) % 26
    inverse_det = mod_inverse(determinant)

    inverse_key = [
        (d * inverse_det) % 26,
        (-b * inverse_det) % 26,
        (-c * inverse_det) % 26,
        (a * inverse_det) % 26
    ]

    ia, ib, ic, id_ = inverse_key
    result = ""

    for i in range(0, len(text), 2):
        x = ord(text[i]) - ord("A")
        y = ord(text[i + 1]) - ord("A")

        first = (ia * x + ib * y) % 26
        second = (ic * x + id_ * y) % 26

        result += chr(first + 65)
        result += chr(second + 65)

    return result