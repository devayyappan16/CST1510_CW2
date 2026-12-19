
import streamlit as st

from app_model.session import require_login
from app_model.ai import ask_ai, build_data_summary

st.title("Ask the COVID-19 AI Assistant")

require_login()

st.write(
    "Ask questions about the COVID-19 data stored in the database."
)

# Initialise chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Accept a new question
prompt = st.chat_input("Ask a question about COVID-19 data...")

if prompt:
    st.session_state.chat_history.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    try:
        data_summary = build_data_summary()

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful COVID-19 data assistant. "
                    "Answer questions using the following database summary. "
                    "If the information is not available, say so.\n\n"
                    + data_summary
                )
            }
        ]

        messages.extend(st.session_state.chat_history)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = ask_ai(messages)
                st.write(answer)

        st.session_state.chat_history.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as error:
        st.error(f"Something went wrong: {error}")
