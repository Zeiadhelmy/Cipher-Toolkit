COMMON_PASSWORDS = {
    "123456", "password", "12345678", "qwerty", "123456789",
    "12345", "111111", "1234567", "admin", "letmein", "welcome"
}

SPECIAL_CHARS = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"


def check_password_strength(password):
    """
    Evaluate password strength based on clear security rules.
    Returns a tuple: (strength_label, score, feedback_list)
    """
    if not isinstance(password, str) or not password:
        raise ValueError("Password must be a non-empty string.")

    feedback = []
    score = 0

    # Rule 0: Check against common passwords
    if password.lower() in COMMON_PASSWORDS:
        return "Weak", 0, ["Password is too common and easily guessed."]

    # Rule 1: Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ recommended).")

    # Rule 2: Uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # Rule 3: Lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # Rule 4: Digits
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    # Rule 5: Special characters
    if any(char in SPECIAL_CHARS for char in password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g., !, @, #, $).")

    # Determine final strength rating (max score is 6)
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, feedback