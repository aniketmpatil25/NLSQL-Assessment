

import os
import sqlite3
from dotenv import load_dotenv
from google import genai

load_dotenv()

# ✅ Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ Run SQL on SQLite
def run_sql(sql: str):
    conn = sqlite3.connect("clinic.db")
    cur = conn.cursor()

    try:
        cur.execute(sql)
        rows = cur.fetchall()
        columns = [desc[0] for desc in cur.description] if cur.description else []
        return [dict(zip(columns, row)) for row in rows]
    except Exception as e:
        return {"error": str(e)}
    finally:
        conn.close()

# ✅ Generate SQL using Gemini
def generate_sql(question: str):
    prompt = f"""
You are an expert SQL generator.

Database schema:
- patients(id, name, age, gender)
- doctors(id, name, specialization)
- appointments(id, patient_id, doctor_id, date)

Convert the following natural language question into SQL.
Only return SQL query, nothing else.

Question: {question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    sql = response.text.strip()
    if sql.startswith("```sql"):
        sql = sql[6:]
    elif sql.startswith("```"):
        sql = sql[3:]
    if sql.endswith("```"):
        sql = sql[:-3]
    return sql.strip()

# ✅ Main function used in FastAPI
def ask_agent(question: str):
    sql = generate_sql(question)
    result = run_sql(sql)

    return {
        "question": question,
        "sql": sql,
        "result": result
    }