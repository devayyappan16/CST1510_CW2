import pandas as pd
from pathlib import Path
from app_model.db import get_connection

CSV_FILE = Path(__file__).parent / "DATA" / "raw.csv"


def load_data():
    if not CSV_FILE.exists():
        print("CSV file not found!")
        return

    df = pd.read_csv(CSV_FILE)

    with get_connection() as conn:
        conn.execute("DELETE FROM records")

        df.to_sql(
            "records",
            conn,
            if_exists="append",
            index=False
        )

    print(f"Successfully imported {len(df)} records!")


if __name__ == "__main__":
    load_data()