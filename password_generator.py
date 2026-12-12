import secrets
import string

def generate_password():
    print("\n--- PASSWORD GENERATOR ---")
    try:
        length = int(input("Password length (8-128): "))
    except ValueError:
        print("Enter a whole number.")
        return
    if not 8 <= length <= 128:
        print("Choose a length between 8 and 128.")
        return
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    password = "".join(secrets.choice(alphabet) for _ in range(length))
    print(f"\nGenerated password:\n{password}")
    print("Store it in a reputable password manager.")
