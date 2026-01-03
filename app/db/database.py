import sqlite3

# Create DB connection
conn = sqlite3.connect("meetings.db", check_same_thread=False)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS meetings (
    id INTEGER PRIMARY KEY,
    date TEXT,
    name TEXT
)
""")
conn.commit()

# Functions
def get_meeting(date, name):
    cursor.execute("SELECT * FROM meetings WHERE date=? AND name=?", (date, name))
    return cursor.fetchone()

def create_meeting(date, name):
    cursor.execute("INSERT INTO meetings (date, name) VALUES (?, ?)", (date, name))
    conn.commit()
