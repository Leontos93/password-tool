import re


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


print(check_password_strength("456123Bog$$$"))
print(check_password_strength("456123"))
print(check_password_strength("456123B"))
print(check_password_strength("456123Bo"))
