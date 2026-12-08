import random
import string

def generate_password():
    print("--- Password Generator ---")
    try:
        length = int(input("Enter the desired password length (minimum 4): "))
        if length < 4:
            print("Password length should be at least 4 characters.")
            return
    except ValueError:
        print("Invalid input! Please enter a valid number.")
        return

    print("\nSelect Complexity Level:")
    print("1. Letters only (a-z, A-Z)")
    print("2. Letters and Numbers (a-z, A-Z, 0-9)")
    print("3. Strong: Letters, Numbers, and Symbols")
    
    complexity = input("Enter choice (1/2/3): ").strip()

    if complexity == '1':
        characters = string.ascii_letters
    elif complexity == '2':
        characters = string.ascii_letters + string.digits
    elif complexity == '3':
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        print("Invalid choice. Defaulting to Strong password.")
        characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    print(f"\nGenerated Password: {password}")

if __name__ == "__main__":
    generate_password()
