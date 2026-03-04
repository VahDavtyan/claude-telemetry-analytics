import sqlite3

DB_PATH = "telemetry_analytics.db"


def get_connection():
    try:
        return sqlite3.connect(DB_PATH)
    except sqlite3.Error as e:
        print(f"Database connection error: {e}")
        raise


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # API requests table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS api_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        user_email TEXT,
        practice TEXT,
        level TEXT,
        timestamp TEXT,
        model TEXT,
        input_tokens INTEGER,
        output_tokens INTEGER,
        cost_usd REAL,
        duration_ms INTEGER
    )
    """)

    # Tool results table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tool_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        user_email TEXT,
        tool_name TEXT,
        success INTEGER,
        duration_ms INTEGER,
        timestamp TEXT
    )
    """)

    # User prompts table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_prompts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        user_email TEXT,
        prompt_length INTEGER,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()