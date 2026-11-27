
def encrypt_caesar(message, shift):
    """
    Encrypt a message using Caesar Cipher.
    """

    result = ""

    for char in message:

        if char.isupper():
            new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            result += new_char

        elif char.islower():
            new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result += new_char

        else:
            result += char

    return result


def decrypt_caesar(message, shift):
    """
    Decrypt a Caesar Cipher message.
    """

    return encrypt_caesar(message, -shift)
