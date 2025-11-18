import secrets
import string

def generate_secure_password(length=12):
    if length < 4:
        raise ValueError("Length must be at least 4 to include all character types.")

    # Required character sets
    lower = secrets.choice(string.ascii_lowercase)
    upper = secrets.choice(string.ascii_uppercase)
    digit = secrets.choice(string.digits)
    punct = secrets.choice(string.punctuation)

    # Fill the rest
    all_chars = string.ascii_letters + string.digits + string.punctuation
    remaining = ''.join(secrets.choice(all_chars) for _ in range(length - 4))

    # Combine and shuffle
    password_list = list(lower + upper + digit + punct + remaining)
    secrets.SystemRandom().shuffle(password_list)

    return ''.join(password_list)

# Example usage:
print("Secure password:", generate_secure_password(16))
