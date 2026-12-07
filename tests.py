from caesar import encrypt_caesar, decrypt_caesar
from vigenere import encrypt_vigenere, decrypt_vigenere
from cracker import crack_caesar
from password_checker import check_password_strength


# ==========================================
# 1. Tests for caesar.py (3 tests)
# ==========================================

def test_caesar_encrypt_decrypt():
    """Test standard encryption and decryption with Caesar cipher."""
    encrypted = encrypt_caesar("Hello, World! 123", 3)
    assert encrypted == "Khoor, Zruog! 123"
    assert decrypt_caesar(encrypted, 3) == "Hello, World! 123"


def test_caesar_large_and_negative_shifts():
    """Test Caesar cipher wrap-around with shifts > 26 and negative shifts."""
    assert encrypt_caesar("abc XYZ", 29) == "def ABC"  # 29 % 26 == 3
    assert encrypt_caesar("def ABC", -3) == "abc XYZ"
    assert decrypt_caesar("abc XYZ", -3) == "def ABC"


def test_caesar_empty_and_symbols_only():
    """Test Caesar cipher on empty strings and non-alphabetic characters."""
    assert encrypt_caesar("", 5) == ""
    assert encrypt_caesar("2026! @#$%", 10) == "2026! @#$%"


# ==========================================
# 2. Tests for vigenere.py (3 tests)
# ==========================================

def test_vigenere_encrypt_decrypt():
    """Test standard encryption and decryption with Vigenere cipher."""
    original = "Attack at Dawn! 06:00"
    key = "LEMON"
    encrypted = encrypt_vigenere(original, key)
    assert encrypted == "Lxfopv ef Rnhr! 06:00"
    assert decrypt_vigenere(encrypted, key) == original


def test_vigenere_case_insensitive_key():
    """Test that lowercase and mixed-case keys produce the same result."""
    msg = "Python Security Project"
    assert encrypt_vigenere(msg, "key") == encrypt_vigenere(msg, "KEY")
    assert encrypt_vigenere(msg, "KeY") == encrypt_vigenere(msg, "KEY")


def test_vigenere_invalid_key():
    """Test that keys with numbers, spaces, or empty strings raise ValueError."""
    for bad_key in ["key123", "my key", "", "!@#"]:
        try:
            encrypt_vigenere("Secret", bad_key)
            assert False, f"Expected ValueError for invalid key: {bad_key}"
        except ValueError:
            pass

        try:
            decrypt_vigenere("Secret", bad_key)
            assert False, f"Expected ValueError for invalid key: {bad_key}"
        except ValueError:
            pass


# ==========================================
# 3. Tests for cracker.py (3 tests)
# ==========================================

def test_crack_caesar_valid():
    """Test auto-cracking a standard English sentence."""
    original = "Security is very important when building Python applications."
    encrypted = encrypt_caesar(original, 7)
    guessed_shift, cracked_text = crack_caesar(encrypted)
    assert guessed_shift == 7
    assert cracked_text == original


def test_crack_caesar_punctuation_and_case():
    """Test that auto-cracking preserves case, numbers, and punctuation."""
    original = "Meet me at the main gate at 10:30 PM! Don't be late."
    encrypted = encrypt_caesar(original, 19)
    guessed_shift, cracked_text = crack_caesar(encrypted)
    assert guessed_shift == 19
    assert cracked_text == original


def test_crack_caesar_invalid_input():
    """Test that empty or non-string inputs raise ValueError."""
    for bad_input in ["   ", "", 12345]:
        try:
            crack_caesar(bad_input)
            assert False, f"Expected ValueError for invalid input: {bad_input}"
        except ValueError:
            pass


# ==========================================
# 4. Tests for password_checker.py (3 tests)
# ==========================================

def test_password_strong_and_medium():
    """Test strong and medium password evaluations."""
    strength_strong, score_strong, feedback_strong = check_password_strength("P@ssw0rd!2026")
    assert strength_strong == "Strong"
    assert score_strong == 6
    assert feedback_strong == []

    strength_med, score_med, feedback_med = check_password_strength("Python2026")
    assert strength_med == "Medium"
    assert 3 <= score_med <= 4
    assert len(feedback_med) > 0


def test_password_weak_and_common():
    """Test common passwords and very short passwords."""
    strength_common, score_common, _ = check_password_strength("password")
    assert strength_common == "Weak"
    assert score_common == 0

    strength_short, score_short, feedback_short = check_password_strength("abc")
    assert strength_short == "Weak"
    assert score_short <= 2
    assert len(feedback_short) >= 3


def test_password_invalid_input():
    """Test that empty or non-string passwords raise ValueError."""
    for bad_pwd in ["", None, 987654]:
        try:
            check_password_strength(bad_pwd)
            assert False, f"Expected ValueError for invalid password: {bad_pwd}"
        except ValueError:
            pass


# ==========================================
# Run all tests
# ==========================================

if __name__ == "__main__":
    test_caesar_encrypt_decrypt()
    test_caesar_large_and_negative_shifts()
    test_caesar_empty_and_symbols_only()

    test_vigenere_encrypt_decrypt()
    test_vigenere_case_insensitive_key()
    test_vigenere_invalid_key()

    test_crack_caesar_valid()
    test_crack_caesar_punctuation_and_case()
    test_crack_caesar_invalid_input()

    test_password_strong_and_medium()
    test_password_weak_and_common()
    test_password_invalid_input()

    print("All 12 tests passed successfully!")