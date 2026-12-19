import streamlit as st
import pandas as pd

from app_model.session import require_login
from app_model.records import get_all_records

st.set_page_config(page_title="COVID-19 Data", layout="wide")

require_login()

st.title("COVID-19 Country Data")
st.write("Explore COVID-19 statistics from different countries.")

# Load records from SQLite
records = get_all_records()
df = pd.DataFrame([dict(row) for row in records])

if df.empty:
    st.warning("No records found in the database.")

else:
    # Filter by continent
    continents = ["All"] + sorted(
        df["continent"].dropna().unique().tolist()
    )

    selected_continent = st.selectbox(
        "Select a continent",
        continents
    )

    if selected_continent != "All":
        df = df[df["continent"] == selected_continent]

    # Search by country
    search = st.text_input("Search for a country")

    if search:
        df = df[
            df["country"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.write(f"Showing {len(df)} countries")

    st.dataframe(df, use_container_width=True)