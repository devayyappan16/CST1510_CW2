from pathlib import Path
from app_model.db import get_connection

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def migrate_users():
    if not USERS_FILE.exists():
        print("No users.txt file found.")
        return

    with get_connection() as conn:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue

                username, password_hash = line.strip().split(",", 1)

                conn.execute(
                    """
                    INSERT OR IGNORE INTO users (username, password_hash)
                    VALUES (?, ?)
                    """,
                    (username, password_hash)
                )

    print("User migration completed!")


if __name__ == "__main__":
    migrate_users()