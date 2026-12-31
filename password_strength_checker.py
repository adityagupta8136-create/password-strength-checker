def check_pass(passstr: str) -> str:
    passlen = len(passstr)
    is_lower = False
    is_upper = False
    is_numeric = False
    is_special = False
    allowed_alnum = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")

    for ch in passstr:
        if ch.islower():
            is_lower = True
        if ch.isupper():
            is_upper = True
        if ch.isdigit():
            is_numeric = True
        if not ch.isspace() and ch not in allowed_alnum:
            is_special = True

    score = sum([is_lower, is_upper, is_numeric, is_special])

    if passlen >= 8 and score == 4:
        return "Strong"
    if passlen >= 6 and score >= 2:
        return "Moderate"
    return "Weak"


def validate_pass() -> None:
    passstr = input("Enter the password: ")
    strength = check_pass(passstr)
    print("The password strength is:", strength)


if __name__ == "__main__":
    validate_pass()
