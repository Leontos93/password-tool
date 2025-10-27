import re
import string
import random


def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) < 8:
        feedback.append("❌ Пароль занадто короткий (має бути не менше 8 символів).")
    elif len(password) >= 12:
        score += 2
        feedback.append("✅ Чудова довжина (12+ символів).")
    else:
        score += 1
        feedback.append("✅ Достатня довжина (8-11 символів).")

    if re.search(r"[A-Z]", password):
        score += 1
        feedback.append("✅ Є великі літери.")
    else:
        feedback.append("❌ Немає великих літер.")

    if re.search(r"[a-z]", password):
        score += 1
        feedback.append("✅ Є малі літери.")
    else:
        feedback.append("❌ Немає малих літер.")

    if re.search(r"[0-9]", password):
        score += 1
        feedback.append("✅ Є цифри.")
    else:
        feedback.append("❌ Немає цифр.")

    if re.search(r"[\W_]", password):
        score += 1
        feedback.append("✅ Є спеціальні символи.")
    else:
        feedback.append("❌ Немає спеціальних символів.")

    # Визначення рівня надійності на основі балів
    if score < 3:
        strength = "Дуже слабкий"
    elif score < 4:
        strength = "Слабкий"
    elif score < 5:
        strength = "Середній"
    elif score < 6:
        strength = "Надійний"
    else:
        strength = "Дуже надійний"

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
