import streamlit as st
import pandas as pd

from app_model.session import require_login
from app_model.records import get_all_records

st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")

require_login()

st.title("COVID-19 Dashboard")
st.write("Worldwide COVID-19 statistics.")

@st.cache_data
def load_records():
    records = get_all_records()
    return pd.DataFrame([dict(row) for row in records])


df = load_records()

if df.empty:
    st.warning("No data available.")

else:
    # Calculate statistics
    total_countries = len(df)
    total_cases = df["cases"].sum()
    total_deaths = df["deaths"].sum()
    average_cases = df["cases"].mean()

    # Display metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Countries", f"{total_countries:,}")
    col2.metric("Total Cases", f"{total_cases:,.0f}")
    col3.metric("Total Deaths", f"{total_deaths:,.0f}")
    col4.metric("Average Cases", f"{average_cases:,.0f}")

    st.divider()

    # Top 10 countries by cases
    st.subheader("Top 10 Countries by COVID-19 Cases")

    top_countries = df.nlargest(10, "cases")
    st.bar_chart(
        top_countries.set_index("country")["cases"]
    )

    # Death statistics
    st.subheader("Top 10 Countries by Deaths")

    top_deaths = df.nlargest(10, "deaths")
    st.bar_chart(
        top_deaths.set_index("country")["deaths"]
    )