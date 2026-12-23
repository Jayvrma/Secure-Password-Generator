import secrets
import string

MIN_LENGTH = 12
MAX_LENGTH = 16
MIN_PER_TYPE = 3

CHARACTER_TYPES = [
    string.ascii_uppercase,
    string.ascii_lowercase,
    string.digits,
    string.punctuation,
]


def generate_password():
    """Return a random 12-16 character password with at least 3 of each character type."""
    length = MIN_LENGTH + secrets.randbelow(MAX_LENGTH - MIN_LENGTH + 1)

    password = [
        secrets.choice(characters)
        for characters in CHARACTER_TYPES
        for _ in range(MIN_PER_TYPE)
    ]
    while len(password) < length:
        password.append(secrets.choice(secrets.choice(CHARACTER_TYPES)))

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


if __name__ == "__main__":
    print(generate_password())
