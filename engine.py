import sqlite3
import pandas as pd

DB_PATH = "data/ecommerce.db"   # change if needed
import re

def clean_sql(query: str) -> str:
    # remove ```sql and ```
    query = re.sub(r"```sql", "", query, flags=re.IGNORECASE)
    query = query.replace("```", "")

    return query.strip()

def run_sql(query):
    conn = sqlite3.connect(DB_PATH)
    try:
        df=pd.read_sql_query(query,conn)
        return df
    except Exception as e:
        print("SQL Error:",str(e))
        return pd.DataFrame()
    finally:

        conn.close()
    