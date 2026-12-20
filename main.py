from app_model.schema import create_tables
from load_data import load_data
import streamlit as st

from app_model.users import login_user, register_user
from app_model.session import init_session, log_in, log_out

st.set_page_config(
    page_title="COVID-19 Data App",
    page_icon="🦠",
    layout="wide"
)
create_tables()
load_data()
init_session()

st.title("COVID-19 Data Application")

if not st.session_state.logged_in:

    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")

            if submitted:
                success, message = login_user(username, password)

                if success:
                    log_in(username.strip())
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input(
                "Choose a password",
                type="password"
            )
            submitted = st.form_submit_button("Register")

            if submitted:
                success, message = register_user(
                    new_username,
                    new_password
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

else:
    st.success(f"Welcome, {st.session_state.username}!")
    st.write("You are successfully logged in.")

    if st.button("Logout"):
        log_out()
        st.rerun()