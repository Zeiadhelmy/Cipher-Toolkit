from caesar import decrypt_caesar

# Average frequency (%) of each letter in standard English text
ENGLISH_FREQ = {
    'A': 8.17, 'B': 1.49, 'C': 2.78, 'D': 4.25, 'E': 12.70,
    'F': 2.23, 'G': 2.02, 'H': 6.09, 'I': 6.97, 'J': 0.15,
    'K': 0.77, 'L': 4.03, 'M': 2.41, 'N': 6.75, 'O': 7.51,
    'P': 1.93, 'Q': 0.10, 'R': 5.99, 'S': 6.33, 'T': 9.06,
    'U': 2.76, 'V': 0.98, 'W': 2.36, 'X': 0.15, 'Y': 1.97,
    'Z': 0.07
}


def _score_english_text(text):
    """
    Score how likely a text is to be valid English based on letter frequencies.
    """
    score = 0.0
    for char in text.upper():
        if char in ENGLISH_FREQ:
            score += ENGLISH_FREQ[char]
    return score


def crack_caesar(ciphertext):
    """
    Automatically crack a Caesar Cipher using letter-frequency analysis.
    Returns a tuple: (best_shift, cracked_message)
    """
    if not isinstance(ciphertext, str) or not ciphertext.strip():
        raise ValueError("Ciphertext must be a non-empty string.")

    best_shift = 0
    best_message = ciphertext
    highest_score = -1.0

    for shift in range(26):
        candidate = decrypt_caesar(ciphertext, shift)
        score = _score_english_text(candidate)

        if score > highest_score:
            highest_score = score
            best_shift = shift
            best_message = candidate

    return best_shift, best_message