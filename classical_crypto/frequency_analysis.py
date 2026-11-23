
from collections import Counter
import string


def frequency_analysis(ciphertext):
    letters = [
        char.upper()
        for char in ciphertext
        if char.isalpha() and char.isascii()
    ]

    if not letters:
        return {}

    total = len(letters)
    counts = Counter(letters)

    frequencies = {}

    for letter in string.ascii_uppercase:
        count = counts.get(letter, 0)
        frequencies[letter] = {
            "count": count,
            "percentage": round((count / total) * 100, 2)
        }

    return frequencies
