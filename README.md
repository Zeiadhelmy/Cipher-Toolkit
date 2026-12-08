# Cipher Toolkit

A small Python command-line project for learning classical encryption and basic password checking. It includes Caesar and Vigenere ciphers, a Caesar cipher cracker, and a password strength checker.

## Features

- **Caesar cipher:** encrypt and decrypt messages with a numeric shift.
- **Vigenere cipher:** encrypt and decrypt messages with a letter-only key.
- **Caesar cracker:** try all 26 possible shifts and rank the results using common English letter frequencies.
- **Password checker:** give a password a score out of 6 and show suggestions for improving it.
- **Input checks:** reject invalid message types, shifts, and Vigenere keys with clear error messages.
- **Tests:** run the included tests to check normal cases and invalid inputs.

## Project files

| File | What it does |
|---|---|
| `main.py` | Shows the menu and connects the tools. |
| `caesar.py` | Caesar encryption and decryption. |
| `vigenere.py` | Vigenere encryption and decryption. |
| `cracker.py` | Tries Caesar shifts and scores possible messages. |
| `password_checker.py` | Checks password rules and gives feedback. |
| `tests.py` | Contains the project's tests. |

## Requirements

- Python 3.8 or newer
- No extra packages are needed. The project uses the Python standard library only.

## Setup

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Check that Python is installed:

   ```bash
   python --version
   ```

There is no package installation step because the project does not use external libraries.

## Run the program

In the project folder, run:

```bash
python main.py
```

Choose an option from the menu:

```text
===== CIPHER TOOLKIT =====
1. Caesar Encryption
2. Caesar Decryption
3. Crack Caesar Cipher (Auto)
4. Vigenere Encryption
5. Vigenere Decryption
6. Password Strength Checker
7. Exit
```

### Example: Caesar encryption

```text
Choose an option (1-7): 1
Enter your message: Hello, World!
Enter shift number: 3
Encrypted message: Khoor, Zruog!
```

### Example: Vigenere encryption

```text
Choose an option (1-7): 4
Enter your message: Attack at Dawn!
Enter encryption key: LEMON
Encrypted message: Lxfopv ef Rnhr!
```

## Run the tests

From the same folder, run:

```bash
python tests.py
```

If all tests pass, the program prints:

```text
All 15 tests passed successfully!
```

The tests cover encryption and decryption, large and negative Caesar shifts, letter case and punctuation, invalid keys and input types, Caesar cracking, and password strength results.

## How the Caesar cracker works

The cracker does not ask the user for the shift. It tries each shift from 0 to 25, decrypts the message, and gives each result a score based on the usual frequency of English letters. It returns the result with the highest score.

This is a simple frequency-based method, not a guaranteed solution. It can choose the wrong result for very short messages, unusual text, or text that is not English.

## Password checker rules

The checker gives points for these rules:

- Length of at least 8 characters (12 or more gets 2 points).
- At least one uppercase letter.
- At least one lowercase letter.
- At least one number.
- At least one special character.

The result is labelled **Weak**, **Medium**, or **Strong** based on the score. A password in the common-password list is immediately marked as weak.

## Input and error handling

- Caesar messages must be strings and shifts must be integers.
- Vigenere messages must be strings. Keys must be non-empty English letters (A-Z).
- The password checker requires a non-empty string.
- The command-line menu catches input errors and displays a message instead of stopping on common invalid entries.

## Limitations and security note

Caesar and Vigenere are classical ciphers for learning purposes. They are not secure for protecting real or sensitive information. The password checker uses a small list of common passwords and simple rules, so it should not be treated as a full password-security service.

## Team work

This project was developed as a course team project. Add the final team member names and each person's contribution here before submission.

| Team member | Contribution |
|---|---|
| Zeiad Helmy | Worked on main ciphering files , main.py file and tests file|
| Omar Alaa | Worked on caesar cracker , README file and tests file|
| Yomna Ahmed | Worked on Password checker and tests file|

## Possible future improvements

- Add more common passwords to the password list.
- Improve the Caesar cracker by checking common words as well as letter frequencies.
- Add more tests for unusual messages and password inputs.
- Save results or settings between program runs.

