from app_model.db import get_connection


def create_tables():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT UNIQUE NOT NULL COLLATE NOCASE,
                password_hash TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS records (
                id INTEGER PRIMARY KEY,
                country TEXT NOT NULL,
                continent TEXT,
                population INTEGER,
                cases INTEGER,
                todayCases INTEGER,
                deaths INTEGER,
                todayDeaths INTEGER,
                recovered INTEGER,
                active INTEGER,
                critical INTEGER,
                casesPerOneMillion REAL,
                deathsPerOneMillion REAL,
                updated INTEGER
            )
        """)


if __name__ == "__main__":
    create_tables()
    print("Database tables created successfully!")