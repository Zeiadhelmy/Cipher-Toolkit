
def encrypt_vigenere(message, key):
    """
    Encrypt a message using Vigenere Cipher.
    """

    if not key.isalpha():
        raise ValueError("Key must contain letters only.")

    result = ""
    key = key.upper()
    key_index = 0

    for char in message:

        if char.isalpha():

            shift = ord(key[key_index % len(key)]) - ord('A')

            if char.isupper():
                new_char = chr(
                    (ord(char) - ord('A') + shift) % 26 + ord('A')
                )
            else:
                new_char = chr(
                    (ord(char) - ord('a') + shift) % 26 + ord('a')
                )

            result += new_char
            key_index += 1

        else:
            result += char

    return result


def decrypt_vigenere(message, key):
    """
    Decrypt a Vigenere Cipher message.
    """

    if not key.isalpha():
        raise ValueError("Key must contain letters only.")

    result = ""
    key = key.upper()
    key_index = 0

    for char in message:

        if char.isalpha():

            shift = ord(key[key_index % len(key)]) - ord('A')

            if char.isupper():
                new_char = chr(
                    (ord(char) - ord('A') - shift) % 26 + ord('A')
                )
            else:
                new_char = chr(
                    (ord(char) - ord('a') - shift) % 26 + ord('a')
                )

            result += new_char
            key_index += 1

        else:
            result += char

    return result
