import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Length check
    if len(password) >= 8:
        strength += 1
    else:
        remarks += "Password should be at least 8 characters long.\n"

    # Uppercase and lowercase check
    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        strength += 1
    else:
        remarks += "Password should have both uppercase and lowercase letters.\n"

    # Digit check
    if re.search(r"\d", password):
        strength += 1
    else:
        remarks += "Password should contain at least one digit.\n"

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        remarks += "Password should contain at least one special character (!,@,#,$,...).\n"

    # Strength rating
    if strength == 4:
        return "Strong Password "
    elif strength == 3:
        return "Medium Password \n" + remarks
    else:
        return "Weak Password \n" + remarks

# Example usage
password = input("Enter your password: ")
print(check_password_strength(password))
