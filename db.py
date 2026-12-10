import sqlite3


DB_NAME = "tracker.db"

# Initialize the connection and enforced that foreign keys can be used.
def connect():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():   
# Creates the tables if does not exist
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Sneakers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                brand TEXT,
                model TEXT NOT NULL
            )        
""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS Runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                run_type TEXT,
                distance REAL,
                time INTEGER,
                avg_hr INTEGER,
                zone INTEGER,
                sneaker_id INTEGER,
                FOREIGN KEY (sneaker_id) REFERENCES Sneakers(id)
            
            )

""")
