def caesar_brute_force(ciphertext):
    results = []

    for key in range(1, 26):
        decrypted_text = ""

        for char in ciphertext:
            if char.isalpha() and char.isascii():
                base = ord("A") if char.isupper() else ord("a")

                decrypted_char = chr(
                    (ord(char) - base - key) % 26 + base
                )

                decrypted_text += decrypted_char
            else:
                decrypted_text += char

        results.append({
            "key": key,
            "text": decrypted_text
        })

    return results
