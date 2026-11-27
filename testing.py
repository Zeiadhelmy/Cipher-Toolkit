
from vigenere import encrypt_vigenere, decrypt_vigenere

message = "9797 "
key = "abcdefg"

encrypted = encrypt_vigenere(message, key)
print("Encrypted:", encrypted)

decrypted = decrypt_vigenere(encrypted, key)
print("Decrypted:", decrypted)
