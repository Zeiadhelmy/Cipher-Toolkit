def _check_inputs(message, key):
    """Check that the message and key have the right format."""
    if not isinstance(message, str):
        raise ValueError("Message must be a string.")
    if not isinstance(key, str) or not key:
        raise ValueError("Key must be a non-empty string containing letters only.")
    if not key.isascii() or not key.isalpha():
        raise ValueError("Key must contain English letters only (A-Z).")


def encrypt_vigenere(message, key):
    """Encrypt a message using the Vigenere cipher."""
    _check_inputs(message, key)

    result = ""
    key = key.upper()
    key_index = 0

    for char in message:
        if 'A' <= char <= 'Z':
            shift = ord(key[key_index % len(key)]) - ord('A')
            new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            result += new_char
            key_index += 1
        elif 'a' <= char <= 'z':
            shift = ord(key[key_index % len(key)]) - ord('A')
            new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result += new_char
            key_index += 1
        else:
            result += char

    return result


def decrypt_vigenere(message, key):
    """Decrypt a message using the Vigenere cipher."""
    _check_inputs(message, key)

    result = ""
    key = key.upper()
    key_index = 0

    for char in message:
        if 'A' <= char <= 'Z':
            shift = ord(key[key_index % len(key)]) - ord('A')
            new_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            result += new_char
            key_index += 1
        elif 'a' <= char <= 'z':
            shift = ord(key[key_index % len(key)]) - ord('A')
            new_char = chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            result += new_char
            key_index += 1
        else:
            result += char

    return result

