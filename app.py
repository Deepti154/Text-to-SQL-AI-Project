import os, sqlite3, pandas as pd, streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
db = sqlite3.connect("file:sales.db?mode=ro", uri=True)  # read-only
schema = db.execute("SELECT sql FROM sqlite_master WHERE name='sales'").fetchone()[0]

prompt = ChatPromptTemplate.from_template(
    "Table schema:\n{schema}\n\nWrite one SQLite SELECT query for: {question}\n"
    "Return only SQL, no explanation, no markdown."
)
chain = prompt | ChatGroq(model=os.getenv("GROQ_MODEL")) | StrOutputParser()

st.title("AI Data Analyst Assistant")
question = st.text_input("Ask your question")
if question:
    sql = chain.invoke({"schema": schema, "question": question}).strip().strip("`")
    sql = sql.removeprefix("sql").strip()
    st.code(sql, language="sql")
    try:
        st.dataframe(pd.read_sql_query(sql, db))
    except Exception as e:
        st.error(f"Query fail hui: {e}")