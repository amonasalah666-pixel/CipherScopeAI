def create_matrix(key):
    key = key.upper().replace("J", "I")

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    chars = []

    for char in key + alphabet:
        if char.isalpha() and char not in chars:
            chars.append(char)

    return [chars[i:i + 5] for i in range(0, 25, 5)]


def prepare_text(text):
    text = "".join(
        char for char in text.upper()
        if char.isalpha()
    ).replace("J", "I")

    pairs = []
    i = 0

    while i < len(text):
        first = text[i]

        if i + 1 >= len(text):
            second = "X"
            i += 1

        elif text[i] == text[i + 1]:
            second = "X"
            i += 1

        else:
            second = text[i + 1]
            i += 2

        pairs.append(first + second)

    return pairs


def playfair_encrypt(text, key):
    matrix = create_matrix(key)
    pairs = prepare_text(text)

    result = ""

    for pair in pairs:
        a, b = pair

        row_a = col_a = row_b = col_b = 0

        for r in range(5):
            for c in range(5):
                if matrix[r][c] == a:
                    row_a, col_a = r, c

                if matrix[r][c] == b:
                    row_b, col_b = r, c

        if row_a == row_b:
            result += matrix[row_a][(col_a + 1) % 5]
            result += matrix[row_b][(col_b + 1) % 5]

        elif col_a == col_b:
            result += matrix[(row_a + 1) % 5][col_a]
            result += matrix[(row_b + 1) % 5][col_b]

        else:
            result += matrix[row_a][col_b]
            result += matrix[row_b][col_a]

    return result


def playfair_decrypt(text, key):
    matrix = create_matrix(key)

    text = "".join(
        char for char in text.upper()
        if char.isalpha()
    ).replace("J", "I")

    if len(text) % 2 != 0:
        raise ValueError("Ciphertext length must be even.")

    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]

        row_a = col_a = row_b = col_b = 0

        for r in range(5):
            for c in range(5):
                if matrix[r][c] == a:
                    row_a, col_a = r, c

                if matrix[r][c] == b:
                    row_b, col_b = r, c

        if row_a == row_b:
            result += matrix[row_a][(col_a - 1) % 5]
            result += matrix[row_b][(col_b - 1) % 5]

        elif col_a == col_b:
            result += matrix[(row_a - 1) % 5][col_a]
            result += matrix[(row_b - 1) % 5][col_b]

        else:
            result += matrix[row_a][col_b]
            result += matrix[row_b][col_a]

    return result