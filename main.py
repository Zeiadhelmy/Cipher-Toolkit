
from caesar import encrypt_caesar, decrypt_caesar
from vigenere import encrypt_vigenere, decrypt_vigenere
from password_checker import check_password_strength


def main():
    """Run the main menu of the Cipher Toolkit."""

    while True:
        print("\n===== CIPHER TOOLKIT =====")
        print("1. Caesar Encryption")
        print("2. Caesar Decryption")
        print("3. Vigenere Encryption")
        print("4. Vigenere Decryption")
        print("5. Password Strength Checker")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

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
                message = input("Enter your message: ")
                key = input("Enter encryption key: ")
                print("Encrypted message:", encrypt_vigenere(message, key))

            elif choice == "4":
                message = input("Enter your message: ")
                key = input("Enter decryption key: ")
                print("Decrypted message:", decrypt_vigenere(message, key))

            elif choice == "5":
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

            elif choice == "6":
                print("Thank you for using Cipher Toolkit!")
                break

            else:
                print("Invalid choice. Please choose from 1 to 6.")

        except ValueError as error:
            print("Input Error:", error)


if __name__ == "__main__":
    main()
