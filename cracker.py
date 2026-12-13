from caesar import decrypt_caesar

# Approximate letter frequencies in English.
ENGLISH_FREQ = {
    'A': 8.17, 'B': 1.49, 'C': 2.78, 'D': 4.25, 'E': 12.70,
    'F': 2.23, 'G': 2.02, 'H': 6.09, 'I': 6.97, 'J': 0.15,
    'K': 0.77, 'L': 4.03, 'M': 2.41, 'N': 6.75, 'O': 7.51,
    'P': 1.93, 'Q': 0.10, 'R': 5.99, 'S': 6.33, 'T': 9.06,
    'U': 2.76, 'V': 0.98, 'W': 2.36, 'X': 0.15, 'Y': 1.97,
    'Z': 0.07
}



def _score_english_text(text):
    """Compare the letter distribution with English frequencies."""

    letters = [char for char in text.upper() if char in ENGLISH_FREQ]
    total = len(letters)

    if total == 0:
        return float("inf")

    score = 0.0

    for char, frequency in ENGLISH_FREQ.items():
        observed = letters.count(char)
        expected = total * frequency / 100

        score += (observed - expected) ** 2 / expected

    return score



def crack_caesar(ciphertext):
    """Try every shift and return the most likely message and shift."""
    if not isinstance(ciphertext, str) or not ciphertext.strip():
        raise ValueError("Ciphertext must be a non-empty string.")

    best_shift = 0
    best_message = ciphertext
    lowest_score = float("inf")

    for shift in range(26):
        candidate = decrypt_caesar(ciphertext, shift)
        score = _score_english_text(candidate)

        if score < lowest_score:
            lowest_score = score
            best_shift = shift
            best_message = candidate

    return best_shift, best_message
