
import requests
import pandas as pd
from pathlib import Path


URL = "https://disease.sh/v3/covid-19/countries"

KEEP = [
    "country",
    "continent",
    "population",
    "cases",
    "todayCases",
    "deaths",
    "todayDeaths",
    "recovered",
    "active",
    "critical",
    "casesPerOneMillion",
    "deathsPerOneMillion",
    "updated"
]


def fetch_data():
    response = requests.get(URL, timeout=10)
    response.raise_for_status()

    data = response.json()

    df = pd.json_normalize(data)

    df = df[KEEP]

    df = df.dropna(subset=["country", "cases", "deaths"])

    return df


def main():
    df = fetch_data()

    data_folder = Path(__file__).parent / "DATA"
    data_folder.mkdir(exist_ok=True)

    output_file = data_folder / "raw.csv"

    df.to_csv(output_file, index=False)

    print("COVID-19 data downloaded successfully!")
    print(f"Number of countries: {len(df)}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()
print("fetch_data.py is running...")