import pandas as pd
from app_model.records import get_all_records
from openai import OpenAI
import streamlit as st


AI_SETTINGS = {
    "model": "openai/gpt-oss-120b",
    "base_url": "https://api.groq.com/openai/v1"
}


def make_client():
    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except (FileNotFoundError, KeyError):
        return None

    if not api_key:
        return None

    return OpenAI(
        api_key=api_key,
        base_url=AI_SETTINGS["base_url"]
    )


def ask_ai(messages):
    client = make_client()

    if client is None:
        return "AI is unavailable. Please configure your Groq API key."

    response = client.chat.completions.create(
        model=AI_SETTINGS["model"],
        messages=messages,
        temperature=0.3
    )

    return response.choices[0].message.content
def build_data_summary():
    records = get_all_records()

    if not records:
        return "The COVID-19 database is currently empty."

    df = pd.DataFrame([dict(row) for row in records])

    top_countries = df.nlargest(10, "cases")[
        ["country", "cases", "deaths", "active"]
    ]

    summary = f"""
COVID-19 DATABASE SUMMARY

Total countries: {len(df)}

Available columns:
{", ".join(df.columns)}

Statistical summary:
{df.describe().to_string()}

TOP 10 COUNTRIES BY CASES:
{top_countries.to_string(index=False)}
"""

    return summary