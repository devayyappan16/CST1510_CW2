from app_model.db import get_connection


def get_all_records():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM records ORDER BY country"
        ).fetchall()


def get_record(record_id):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM records WHERE id = ?",
            (record_id,)
        ).fetchone()


def add_record(country, continent, population, cases, deaths):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO records
            (country, continent, population, cases, deaths)
            VALUES (?, ?, ?, ?, ?)
            """,
            (country, continent, population, cases, deaths)
        )


def update_record(record_id, cases, deaths):
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE records
            SET cases = ?, deaths = ?
            WHERE id = ?
            """,
            (cases, deaths, record_id)
        )


def delete_record(record_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM records WHERE id = ?",
            (record_id,)
        )

def check_column(name):
    with get_connection() as conn:
        columns = {
            row["name"]
            for row in conn.execute("PRAGMA table_info(records)").fetchall()
        }

    if name not in columns:
        raise ValueError(f"Invalid column name: {name}")

    return name
