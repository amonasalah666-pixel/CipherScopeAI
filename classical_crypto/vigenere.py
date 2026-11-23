
def vigenere_encrypt(text, key):
    if not key or not key.isascii() or not key.isalpha():
        raise ValueError("Key must contain English letters only.")

    result = ""
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isascii() and char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')

            encrypted_char = chr(
                (ord(char) - base + shift) % 26 + base
            )
            result += encrypted_char
            key_index += 1
        else:
            result += char

    return result


def vigenere_decrypt(text, key):
    if not key or not key.isascii() or not key.isalpha():
        raise ValueError("Key must contain English letters only.")

    result = ""
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isascii() and char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')

            decrypted_char = chr(
                (ord(char) - base - shift) % 26 + base
            )
            result += decrypted_char
            key_index += 1
        else:
            result += char

    return result
