# AI-Powered Text-to-SQL Application

## Project Overview
This project allows users to interact with their database using natural language instead of writing SQL queries manually.

Users can ask questions in English, and the AI converts those questions into SQL queries and displays the results in a table.

## Features
- Natural Language to SQL Conversion
- AI-powered SQL generation using Groq
- SQLite database integration
- CSV file upload using Pandas
- Interactive interface using Streamlit
- Error handling for invalid SQL queries
- Read-only SQL query execution

## Technologies Used
- Python
- Streamlit
- Pandas
- SQLite
- Groq LLM
- LangChain
- Python-dotenv

## How It Works
1. Upload a CSV file.
2. The application stores data in SQLite.
3. Enter a question in English.
4. AI generates the corresponding SQL query.
5. SQL executes against the database.
6. Results are displayed in a table.

## Installation

```bash
git clone YOUR_REPOSITORY_URL
cd Text-to-SQL-AI-Project
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
```

## Run Application

```bash
streamlit run app.py
```

## Note
This is a learning project. AI-generated SQL queries should be validated before using them for important business decisions.
