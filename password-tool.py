import re
import string
import random


def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) < 8:
        feedback.append("❌ Password is too short (should be at least 8 characters).")
    elif len(password) >= 12:
        score += 2
        feedback.append("✅ Excellent length (12+ characters).")
    else:
        score += 1
        feedback.append("✅ Sufficient length (8-11 characters).")

    if re.search(r"[A-Z]", password):
        score += 1
        feedback.append("✅ Contains uppercase letters.")
    else:
        feedback.append("❌ Missing uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
        feedback.append("✅ Contains lowercase letters.")
    else:
        feedback.append("❌ Missing lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
        feedback.append("✅ Contains digits.")
    else:
        feedback.append("❌ Missing digits.")

    if re.search(r"[\W_]", password):
        score += 1
        feedback.append("✅ Contains special characters.")
    else:
        feedback.append("❌ Missing special characters.")

    if score < 3:
        strength = "Very Weak"
    elif score < 4:
        strength = "Weak"
    elif score < 5:
        strength = "Medium"
    elif score < 6:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, feedback


def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    all_chars = string.ascii_lowercase
    password_chars = []

    password_chars.append(random.choice(string.ascii_lowercase))

    if use_upper:
        all_chars += string.ascii_uppercase
        password_chars.append(random.choice(string.ascii_uppercase))

    if use_digits:
        all_chars += string.digits
        password_chars.append(random.choice(string.digits))

    if use_symbols:
        all_chars += string.punctuation
        password_chars.append(random.choice(string.punctuation))

    if length < len(password_chars):
        length = len(password_chars)

    remaining_length = length - len(password_chars)
    password_chars.extend(random.choices(all_chars, k=remaining_length))

    random.shuffle(password_chars)

    return "".join(password_chars)


def main():
    print("--- Password Tool ---")
    while True:
        print("\nSelect an action:")
        print("1. Check password strength")
        print("2. Generate a new password")
        print("3. Exit")

        choice = input("Your choice (1/2/3): ")

        if choice == "1":
            password = input("Enter a password to check: ")
            strength, feedback = check_password_strength(password)
            print(f"\n--- Check Result ---")
            print(f"Your password strength level: {strength}")
            for item in feedback:
                print(item)
            print("-------------------------")

        elif choice == "2":
            try:
                length = int(input("Enter desired password length (12+ recommended): "))
                if length < 4:
                    print("Length must be at least 4 to include all character types.")
                    continue

                use_upper = input("Use uppercase letters? (yes/no): ").lower() == "yes"
                use_digits = input("Use digits? (yes/no): ").lower() == "yes"
                use_symbols = (
                    input("Use special characters? (yes/no): ").lower() == "yes"
                )

                new_password = generate_password(
                    length, use_upper, use_digits, use_symbols
                )
                print("\n--- Your New Password ---")
                print(f"Generated password: {new_password}")
                print("-------------------------")

            except ValueError:
                print("Error: length must be a number.")

        elif choice == "3":
            print("Thank you for using the tool! Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
