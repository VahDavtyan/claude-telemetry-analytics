import sqlite3
import pandas as pd

DB_PATH = "telemetry_analytics.db"


def get_connection():
    try:
        return sqlite3.connect(DB_PATH)
    except sqlite3.Error as e:
        print(f"Database connection error: {e}")
        raise


def clean_dataframe(df):
    if df.empty:
        return df

    df = df.fillna(0)
    df = df.replace([float("inf"), float("-inf")], 0)

    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except Exception:
            pass

    return df


def token_usage_by_practice():
    conn = get_connection()

    query = """
    SELECT practice,
           SUM(input_tokens + output_tokens) as total_tokens,
           SUM(cost_usd) as total_cost
    FROM api_requests
    GROUP BY practice
    ORDER BY total_tokens DESC
    """

    df = pd.read_sql_query(query, conn)
    conn.close()
    return clean_dataframe(df)


def cost_by_level(practice_filter=None):
    conn = get_connection()

    if practice_filter:
        query = """
        SELECT level,
               SUM(cost_usd) as total_cost,
               COUNT(DISTINCT session_id) as sessions
        FROM api_requests
        WHERE practice = ?
        GROUP BY level
        ORDER BY total_cost DESC
        """
        df = pd.read_sql_query(query, conn, params=[practice_filter])
    else:
        query = """
        SELECT level,
               SUM(cost_usd) as total_cost,
               COUNT(DISTINCT session_id) as sessions
        FROM api_requests
        GROUP BY level
        ORDER BY total_cost DESC
        """
        df = pd.read_sql_query(query, conn)

    conn.close()
    return clean_dataframe(df)


def most_used_tools():
    conn = get_connection()

    query = """
    SELECT tool_name,
           COUNT(*) as usage_count,
           AVG(duration_ms) as avg_duration,
           SUM(success) * 1.0 / COUNT(*) as success_rate
    FROM tool_results
    GROUP BY tool_name
    ORDER BY usage_count DESC
    """

    df = pd.read_sql_query(query, conn)
    conn.close()
    return clean_dataframe(df)


def peak_usage_hours():
    conn = get_connection()

    query = """
    SELECT strftime('%H', timestamp) as hour,
           COUNT(*) as request_count
    FROM api_requests
    GROUP BY hour
    ORDER BY hour
    """

    df = pd.read_sql_query(query, conn)
    conn.close()
    return clean_dataframe(df)