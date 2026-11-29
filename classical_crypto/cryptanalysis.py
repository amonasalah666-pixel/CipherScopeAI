import re
import string
from collections import Counter

from classical_crypto.caesar import caesar_decrypt
from classical_crypto.rail_fence import rail_fence_decrypt
from classical_crypto.vigenere import vigenere_decrypt


ENGLISH_FREQ = [
    8.167, 1.492, 2.782, 4.253, 12.702, 2.228,
    2.015, 6.094, 6.966, 0.153, 0.772, 4.025,
    2.406, 6.749, 7.507, 1.929, 0.095, 5.987,
    6.327, 9.056, 2.758, 0.978, 2.360, 0.150,
    1.974, 0.074
]

COMMON_WORDS = {
    "the", "and", "that", "have", "for", "not", "with",
    "you", "this", "but", "his", "from", "they", "say",
    "her", "she", "will", "one", "all", "would", "there",
    "their", "what", "about", "which", "when", "make",
    "can", "like", "time", "just", "know", "take", "into",
    "year", "your", "good", "some", "could", "them",
    "see", "other", "than", "then", "now", "look",
    "only", "come", "over", "think", "also", "back",
    "after", "use", "two", "how", "our", "work",
    "first", "well", "way", "even", "new", "want",
    "because", "any", "these", "give", "day", "most",
    "people", "is", "are", "was", "were", "to", "of",
    "in", "it", "a", "an", "as", "on", "be", "by"
}

COMMON_BIGRAMS = (
    "th", "he", "in", "er", "an", "re", "on", "at",
    "en", "nd", "ti", "es", "or", "te", "of", "ed",
    "is", "it", "al", "ar", "st", "to", "nt", "ng",
    "se", "ha", "as", "ou", "io", "le", "ve", "co"
)


def english_score(text):
    letters = [c.lower() for c in text if c.isascii() and c.isalpha()]

    if len(letters) < 2:
        return 0.0

    words = re.findall(r"[a-z]+", text.lower())
    word_hits = sum(word in COMMON_WORDS for word in words)

    compact = "".join(letters)
    bigram_hits = sum(compact.count(bg) for bg in COMMON_BIGRAMS)

    word_score = word_hits / max(len(words), 1)
    bigram_score = bigram_hits / max(len(compact) - 1, 1)

    return round((word_score * 75) + (bigram_score * 25), 4)


def caesar_analysis(ciphertext):
    results = []

    for key in range(1, 26):
        plaintext = caesar_decrypt(ciphertext, key)
        results.append({
            "key": key,
            "text": plaintext,
            "score": english_score(plaintext)
        })

    results.sort(key=lambda item: item["score"], reverse=True)

    return {
        "algorithm": "Caesar Cipher",
        "method": "Brute Force + English language scoring",
        "steps": [
            "Generated all 25 possible Caesar shifts.",
            "Decrypted the ciphertext using each shift.",
            "Scored each result using common English words and letter pairs.",
            "Ranked candidates from highest to lowest score."
        ],
        "best_candidate": results[0],
        "candidates": results
    }


def rail_fence_analysis(ciphertext, max_rails=10):
    results = []
    upper = min(max_rails, len(ciphertext) - 1)

    for rails in range(2, upper + 1):
        plaintext = rail_fence_decrypt(ciphertext, rails)
        results.append({
            "key": rails,
            "text": plaintext,
            "score": english_score(plaintext)
        })

    results.sort(key=lambda item: item["score"], reverse=True)

    return {
        "algorithm": "Rail Fence Cipher",
        "method": "Rail count search + English language scoring",
        "steps": [
            f"Tested rail counts from 2 to {upper}.",
            "Decrypted the ciphertext for each rail count.",
            "Scored each candidate using common English words and letter pairs.",
            "Ranked the candidate plaintexts."
        ],
        "best_candidate": results[0] if results else None,
        "candidates": results
    }


def index_of_coincidence(text):
    letters = [c.lower() for c in text if c.isascii() and c.isalpha()]
    n = len(letters)

    if n < 2:
        return 0.0

    counts = Counter(letters)
    numerator = sum(count * (count - 1) for count in counts.values())
    return numerator / (n * (n - 1))


def estimate_vigenere_key_length(ciphertext, max_length=12):
    letters = "".join(
        c.lower() for c in ciphertext if c.isascii() and c.isalpha()
    )

    if len(letters) < 12:
        return []

    results = []

    for length in range(1, min(max_length, len(letters) // 2) + 1):
        columns = [letters[i::length] for i in range(length)]
        scores = [index_of_coincidence(column) for column in columns]
        average = sum(scores) / len(scores)

        results.append({
            "length": length,
            "average_ic": round(average, 5)
        })

    results.sort(key=lambda item: item["average_ic"], reverse=True)
    return results


def best_caesar_shift(column):
    letters = [c.lower() for c in column if c.isascii() and c.isalpha()]

    if not letters:
        return 0

    n = len(letters)
    counts = Counter(letters)
    best_shift = 0
    best_chi = float("inf")

    for shift in range(26):
        chi = 0.0

        for index, expected_percent in enumerate(ENGLISH_FREQ):
            plain_letter = chr(ord("a") + index)
            cipher_letter = chr(ord("a") + ((index + shift) % 26))
            observed = counts.get(cipher_letter, 0)
            expected = n * expected_percent / 100

            if expected:
                chi += ((observed - expected) ** 2) / expected

        if chi < best_chi:
            best_chi = chi
            best_shift = shift

    return best_shift


def vigenere_analysis(ciphertext, max_key_length=12):
    letters = "".join(
        c.lower() for c in ciphertext if c.isascii() and c.isalpha()
    )

    if len(letters) < 20:
        return {
            "algorithm": "Vigenere Cipher",
            "error": "At least 20 English letters are recommended for analysis.",
            "steps": ["The ciphertext is too short for reliable key estimation."]
        }

    length_candidates = estimate_vigenere_key_length(
        ciphertext, max_key_length
    )

    results = []

    for candidate in length_candidates[:5]:
        key_length = candidate["length"]
        key = ""

        for position in range(key_length):
            column = letters[position::key_length]
            shift = best_caesar_shift(column)
            key += chr(ord("A") + shift)

        plaintext = vigenere_decrypt(ciphertext, key)

        results.append({
            "key": key,
            "key_length": key_length,
            "average_ic": candidate["average_ic"],
            "text": plaintext,
            "score": english_score(plaintext)
        })

    results.sort(key=lambda item: item["score"], reverse=True)

    return {
        "algorithm": "Vigenere Cipher",
        "method": "Index of Coincidence + frequency analysis",
        "steps": [
            "Removed spaces and non-English letters for statistical analysis.",
            "Estimated possible key lengths using Index of Coincidence.",
            "Analyzed letter frequencies in each key position.",
            "Estimated key letters using English frequency distribution.",
            "Decrypted and ranked candidate plaintexts."
        ],
        "best_candidate": results[0] if results else None,
        "candidates": results,
        "key_length_candidates": length_candidates
    }


def run_cryptanalysis(ciphertext, algorithm):
    if not ciphertext or not ciphertext.strip():
        raise ValueError("Ciphertext cannot be empty.")

    if not any(c.isascii() and c.isalpha() for c in ciphertext):
        raise ValueError("Ciphertext must contain English letters.")

    if algorithm == "caesar":
        return caesar_analysis(ciphertext)

    if algorithm == "rail_fence":
        return rail_fence_analysis(ciphertext)

    if algorithm == "vigenere":
        return vigenere_analysis(ciphertext)

    if algorithm == "auto":
        return {
            "message": "Automatic detection is not implemented yet.",
            "supported_algorithms": ["caesar", "rail_fence", "vigenere"]
        }

    raise ValueError("Unsupported cryptanalysis algorithm.")
