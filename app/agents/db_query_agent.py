# app/agents/db_query_agent.py

import pandas as pd
from app.db.database import conn  # Use conn from database.py

def query_db(sql):
    """
    Execute SQL query and return results as a list of dict
    """
    df = pd.read_sql(sql, conn)
    return df.to_dict(orient="records")
