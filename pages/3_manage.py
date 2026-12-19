import streamlit as st

from app_model.session import require_login
from app_model.records import (
    get_all_records,
    add_record,
    update_record,
    delete_record
)

st.set_page_config(page_title="Manage Records", layout="wide")

require_login()

st.title("Manage COVID-19 Records")

# Get records from database
records = get_all_records()

# Add a new record
st.subheader("Add a New Record")

with st.form("add_record_form"):
    country = st.text_input("Country")
    continent = st.text_input("Continent")
    population = st.number_input("Population", min_value=0, step=1)
    cases = st.number_input("Cases", min_value=0, step=1)
    deaths = st.number_input("Deaths", min_value=0, step=1)

    submitted = st.form_submit_button("Add Record")

    if submitted:
        if country.strip():
            try:
                add_record(
                    country.strip(),
                    continent.strip(),
                    int(population),
                    int(cases),
                    int(deaths)
                )
                st.success("Record added successfully!")
                st.rerun()
            except Exception as error:
                st.error(f"Could not add record: {error}")
        else:
            st.error("Please enter a country name.")

st.divider()

# Update an existing record
st.subheader("Update a Record")

if records:
    record_options = {
        f"{row['country']} (ID: {row['id']})": row["id"]
        for row in records
    }

    selected = st.selectbox(
        "Choose a record to update",
        list(record_options.keys())
    )

    record_id = record_options[selected]

    current_record = next(
        row for row in records if row["id"] == record_id
    )

    with st.form("update_record_form"):
        new_cases = st.number_input(
            "New cases",
            min_value=0,
            value=int(current_record["cases"] or 0)
        )

        new_deaths = st.number_input(
            "New deaths",
            min_value=0,
            value=int(current_record["deaths"] or 0)
        )

        update_submitted = st.form_submit_button("Update Record")

        if update_submitted:
            update_record(record_id, int(new_cases), int(new_deaths))
            st.success("Record updated successfully!")
            st.rerun()

st.divider()

# Delete a record
st.subheader("Delete a Record")

if records:
    delete_selected = st.selectbox(
        "Choose a record to delete",
        list(record_options.keys()),
        key="delete_record"
    )

    if st.button("Delete Record", key="delete_button"):
        delete_id = record_options[delete_selected]
        delete_record(delete_id)
        st.success("Record deleted successfully!")
        st.rerun()