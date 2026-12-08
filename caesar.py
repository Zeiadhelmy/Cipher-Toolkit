def encrypt_caesar(message, shift):
    """Encrypt a message using the Caesar cipher."""
    if not isinstance(message, str):
        raise ValueError("Message must be a string.")
    if isinstance(shift, bool) or not isinstance(shift, int):
        raise ValueError("Shift must be an integer.")

    result = ""

    for char in message:
        if 'A' <= char <= 'Z':
            new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            result += new_char
        elif 'a' <= char <= 'z':
            new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result += new_char
        else:
            result += char

    return result


def decrypt_caesar(message, shift):
    """Decrypt a message using the Caesar cipher."""
    if not isinstance(message, str):
        raise ValueError("Message must be a string.")
    if isinstance(shift, bool) or not isinstance(shift, int):
        raise ValueError("Shift must be an integer.")

    return encrypt_caesar(message, -shift)

