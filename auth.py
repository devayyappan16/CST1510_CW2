
import bcrypt
from pathlib import Path


USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def hash_password(plain):
    hashed = bcrypt.hashpw(
        plain.encode(),
        bcrypt.gensalt()
    )
    return hashed.decode()


def check_password(plain, stored_hash):
    return bcrypt.checkpw(
        plain.encode(),
        stored_hash.encode()
    )


def register_user(username, password):
    username = username.strip()

    if not username or not password:
        return False, "Username and password are required"

    if "," in username or "\n" in username:
        return False, "Invalid username"

    if len(password.encode()) > 72:
        return False, "Password must not exceed 72 bytes"

    USERS_FILE.parent.mkdir(exist_ok=True)

    if USERS_FILE.exists():
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue

                saved_username, saved_hash = line.strip().split(",", 1)

                if saved_username.lower() == username.lower():
                    return False, "Username already taken"

    hashed = hash_password(password)

    with open(USERS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{username},{hashed}\n")

    return True, "Registration successful"


def login_user(username, password):
    username = username.strip()

    if not username or not password:
        return False, "Username and password are required"

    if len(password.encode()) > 72:
        return False, "Incorrect username or password"

    if not USERS_FILE.exists():
        return False, "Incorrect username or password"

    with open(USERS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            saved_username, saved_hash = line.strip().split(",", 1)

            if saved_username.lower() == username.lower():
                if check_password(password, saved_hash):
                    return True, "Login successful"

                return False, "Incorrect username or password"

    return False, "Incorrect username or password"


# Test registration and login
if __name__ == "__main__":
    print(register_user("ana", "MyPassword123"))

    print(login_user("ana", "MyPassword123"))

    print(login_user("ana", "wrong123"))
