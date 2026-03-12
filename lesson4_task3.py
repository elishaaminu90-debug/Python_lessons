#Write a function that checks passwords 

def check_password(password):
    if len(password) < 8:
        return "Password must be at least 8 characters long."
    if not any(i.isupper() for i in password):
        return "Password must contain at least one uppercase letter."
    if not any(i.islower() for i in password):
        return "Password must contain at least one lowercase letter."
    if not any(i.isdigit() for i in password):
        return "Password must contain at least one digit."
    if not any(i in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/" for i in password):
        return "Password must contain at least one special character."
    return "Password is valid."

user_password = input("Enter a password: ")
print(check_password(user_password))

