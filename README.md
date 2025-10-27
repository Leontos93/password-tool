# Python Password Tool

A simple, command-line tool written in Python to check the strength of a password and generate new, secure ones.

## Features

*   **Password Strength Checker**
    *   Analyzes a password based on multiple criteria:
        *   Length (at least 8 characters is good, 12+ is great)
        *   Presence of uppercase letters (A-Z)
        *   Presence of lowercase letters (a-z)
        *   Presence of digits (0-9)
        *   Presence of special characters (e.g., !, @, #, $)
    *   Provides an overall strength rating (from "Very Weak" to "Very Strong").
    *   Gives detailed feedback on what's good and what could be improved.

*   **Secure Password Generator**
    *   Generates a random password with a specified length.
    *   Allows customization to include or exclude:
        *   Uppercase letters
        *   Digits
        *   Special characters
    *   Ensures that at least one character from each selected category is included for better security.

## Requirements

*   Python 3.x

No external libraries are required. The script uses only standard Python libraries (`re`, `random`, `string`).

## How to Use

1.  Save the code as a Python file (e.g., `password-tool.py`).
2.  Open your terminal or command prompt.
3.  Navigate to the directory where you saved the file.
4.  Run the script with the following command:
    ```bash
    python password-tool.py
    ```
5.  Follow the on-screen menu to choose an action (check a password, generate a new one, or exit).

### Example Interaction

```
--- Password Tool ---

Select an action:
1. Check password strength
2. Generate a new password
3. Exit
Your choice (1/2/3): 1
Enter a password to check: weak

--- Check Result ---
Your password strength level: Very Weak
❌ Password is too short (should be at least 8 characters).
❌ Missing uppercase letters.
✅ Contains lowercase letters.
❌ Missing digits.
❌ Missing special characters.
-------------------------

Select an action:
1. Check password strength
2. Generate a new password
3. Exit
Your choice (1/2/3): 2
Enter desired password length (12+ recommended): 16
Use uppercase letters? (yes/no): yes
Use digits? (yes/no): yes
Use special characters? (yes/no): yes

--- Your New Password ---
Generated password: uN6#k>qB&'L@s9!p
-------------------------
```