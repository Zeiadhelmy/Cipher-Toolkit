COMMON_PASSWORDS = {
    "123456", "password", "12345678", "qwerty", "123456789",
    "12345", "111111", "1234567", "admin", "letmein", "welcome"
}

SPECIAL_CHARS = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"


def check_password_strength(password):
    """Check a password and return its strength, score and suggestions."""
    if not isinstance(password, str) or not password:
        raise ValueError("Password must be a non-empty string.")

    feedback = []
    score = 0

    # Check common passwords first
    if password.lower() in COMMON_PASSWORDS:
        return "Weak", 0, ["Password is too common and easily guessed."]

    # Check the password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ recommended).")

    # Check for an uppercase letter
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # Check for a lowercase letter
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # Check for a number
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    # Check for a special character
    if any(char in SPECIAL_CHARS for char in password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g., !, @, #, $).")

    # Choose the final strength based on the score
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, feedback
