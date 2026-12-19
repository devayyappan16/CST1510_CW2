# COVID-19 Data Application

## Project Overview
This project is a login-protected COVID-19 data application built using Python and Streamlit. It fetches COVID-19 data from an API, stores the information in an SQLite database, and allows users to explore and manage the records. It also includes an AI assistant that can answer questions about the stored data.

## Features
- User registration and login with password hashing.
- Fetching COVID-19 data from an external API.
- Storing data in an SQLite database.
- Viewing and searching COVID-19 records.
- Dashboard with statistics and charts.
- Adding, updating and deleting records.
- AI assistant for questions about the COVID-19 data.

## Requirements
- Python 3
- requests
- pandas
- bcrypt
- streamlit
- openai
- pytest

## Installation

1. Clone or download the project.
2. Open the project folder in a terminal.
3. Create and activate a virtual environment.
4. Install the required packages:

```powershell
pip install -r requirements.txt
```

## Running the Application

Fetch the latest COVID-19 data:

```powershell
python fetch_data.py
```

Create the database tables:

```powershell
python -m app_model.schema
```

Load the CSV data into the database:

```powershell
python load_data.py
```

Start the Streamlit application:

```powershell
streamlit run main.py
```

## Running Tests

```powershell
python -m pytest tests/test_project.py -v
```

## AI Assistant
The application uses the Groq API through the OpenAI Python library. Configure your `GROQ_API_KEY` in `.streamlit/secrets.toml` before using the AI assistant.

## Data and Security
The SQLite database, user data files, virtual environment and API secrets are kept out of Git using `.gitignore`.