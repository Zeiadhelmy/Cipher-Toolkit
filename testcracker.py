from caesar import encrypt_caesar
from cracker import crack_caesar


def test_crack_caesar_valid():
    """Test cracking a normal English sentence encrypted with Caesar cipher."""
    original_text = "Security is very important when building Python applications."
    secret_shift = 7
    encrypted_text = encrypt_caesar(original_text, secret_shift)

    guessed_shift, cracked_text = crack_caesar(encrypted_text)

    assert guessed_shift == secret_shift
    assert cracked_text == original_text


def test_crack_caesar_punctuation_and_case():
    """Test that cracking preserves uppercase, lowercase, numbers, and symbols."""
    original_text = "Meet me at the main gate at 10:30 PM! Don't be late."
    secret_shift = 19
    encrypted_text = encrypt_caesar(original_text, secret_shift)

    guessed_shift, cracked_text = crack_caesar(encrypted_text)

    assert guessed_shift == secret_shift
    assert cracked_text == original_text


def test_crack_caesar_invalid_input():
    """Test that empty strings or non-strings raise ValueError."""
    try:
        crack_caesar("   ")
        assert False, "Expected ValueError for whitespace string"
    except ValueError:
        pass

    try:
        crack_caesar(12345)
        assert False, "Expected ValueError for non-string input"
    except ValueError:
        pass


if __name__ == "__main__":
    test_crack_caesar_valid()
    test_crack_caesar_punctuation_and_case()
    test_crack_caesar_invalid_input()
    print("All cracker tests passed successfully!")