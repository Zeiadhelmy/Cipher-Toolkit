from caesar import encrypt_caesar, decrypt_caesar
from cracker import crack_caesar
from vigenere import encrypt_vigenere, decrypt_vigenere
from password_checker import check_password_strength


def main():
    """Show the menu and run the selected tool."""

    while True:
        print("\n===== CIPHER TOOLKIT =====")
        print("1. Caesar Encryption")
        print("2. Caesar Decryption")
        print("3. Crack Caesar Cipher (Auto)")
        print("4. Vigenere Encryption")
        print("5. Vigenere Decryption")
        print("6. Password Strength Checker")
        print("7. Exit")
        


        choice = input("Choose an option (1-7): ")

        try:
            if choice == "1":
                message = input("Enter your message: ")
                shift = int(input("Enter shift number: "))
                print("Encrypted message:", encrypt_caesar(message, shift))

            elif choice == "2":
                message = input("Enter your message: ")
                shift = int(input("Enter shift number: "))
                print("Decrypted message:", decrypt_caesar(message, shift))

            elif choice == "3":
                ciphertext = input("Enter encrypted Caesar message: ")
                best_shift, cracked_message = crack_caesar(ciphertext)
                print("Detected Shift:", best_shift)
                print("Cracked message:", cracked_message)

            elif choice == "4":
                message = input("Enter your message: ")
                key = input("Enter encryption key: ")
                print("Encrypted message:", encrypt_vigenere(message, key))

            elif choice == "5":
                message = input("Enter your message: ")
                key = input("Enter decryption key: ")
                print("Decrypted message:", decrypt_vigenere(message, key))

            elif choice == "6":
                password = input("Enter your password: ")
                strength, score, feedback = check_password_strength(password)

                print("Password Strength:", strength)
                print("Password Score:", score, "/ 6")

                if feedback:
                    print("Suggestions:")
                    for suggestion in feedback:
                        print("-", suggestion)
                else:
                    print("Your password meets all security rules!")

            elif choice == "7":
                print("Thank you for using Cipher Toolkit!")
                break

            else:
                print("Invalid choice. Please choose from 1 to 7.")

        except ValueError as error:
            print("Input Error:", error)


if __name__ == "__main__":
    main()
    