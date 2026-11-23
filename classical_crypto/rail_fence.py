def rail_fence_encrypt(text, rails):
    if rails < 2:
        raise ValueError("Number of rails must be at least 2.")

    fence = [""] * rails
    row = 0
    direction = 1

    for char in text:
        fence[row] += char

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    return "".join(fence)


def rail_fence_decrypt(ciphertext, rails):
    if rails < 2:
        raise ValueError("Number of rails must be at least 2.")

    if not ciphertext:
        return ""

    pattern = []
    row = 0
    direction = 1

    for _ in ciphertext:
        pattern.append(row)

        if row == 0:
            direction = 1
        elif row == rails - 1:
            direction = -1

        row += direction

    counts = [pattern.count(r) for r in range(rails)]

    rail_chars = []
    index = 0

    for count in counts:
        rail_chars.append(list(ciphertext[index:index + count]))
        index += count

    positions = [0] * rails
    result = ""

    for rail in pattern:
        result += rail_chars[rail][positions[rail]]
        positions[rail] += 1

    return result