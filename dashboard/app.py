import streamlit as st
import pandas as pd
from analytics.metrics import (
    token_usage_by_practice,
    cost_by_level,
    most_used_tools,
    peak_usage_hours,
    get_connection,
)

st.set_page_config(page_title="Claude Code Telemetry Analytics", layout="wide")

st.title("📊 Claude Code Telemetry Analytics Platform")

# ==========================
# KPI SECTION
# ==========================

def get_kpis():
    conn = get_connection()
    df = pd.read_sql_query("""
        SELECT 
            SUM(cost_usd) as total_cost,
            SUM(input_tokens + output_tokens) as total_tokens,
            COUNT(DISTINCT session_id) as total_sessions,
            COUNT(*) as total_requests
        FROM api_requests
    """, conn)
    conn.close()

    df = df.fillna(0)
    return df.iloc[0]


try:
    kpis = get_kpis()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Total Cost ($)", f"{kpis.total_cost:.2f}")
    col2.metric("🔢 Total Tokens", int(kpis.total_tokens))
    col3.metric("🧑‍💻 Total Sessions", int(kpis.total_sessions))
    col4.metric("📡 API Requests", int(kpis.total_requests))

except Exception as e:
    st.error(f"Failed to load KPI metrics: {e}")

st.divider()

# ==========================
# PRACTICE FILTER
# ==========================

df_practice = token_usage_by_practice()

practice_list = (
    df_practice["practice"]
    .dropna()
    .astype(str)
    .tolist()
)

selected_practice = st.selectbox(
    "Filter by Engineering Practice",
    ["All"] + practice_list
)

# ==========================
# TOKEN USAGE
# ==========================

st.header("Token Usage by Practice")

df_tokens = token_usage_by_practice()

if selected_practice != "All":
    df_tokens = df_tokens[df_tokens["practice"] == selected_practice]

st.dataframe(df_tokens, use_container_width=True)

if not df_tokens.empty and df_tokens["total_tokens"].sum() > 0:
    st.bar_chart(df_tokens.set_index("practice")["total_tokens"])
else:
    st.info("No data available for selected filter.")

st.divider()

# ==========================
# COST BY LEVEL
# ==========================

st.header("Cost by Seniority Level")

if selected_practice != "All":
    df_cost = cost_by_level(selected_practice)
else:
    df_cost = cost_by_level()

st.dataframe(df_cost, use_container_width=True)

if not df_cost.empty and df_cost["total_cost"].sum() > 0:
    st.bar_chart(df_cost.set_index("level")["total_cost"])
else:
    st.info("No cost data available.")

st.divider()

# ==========================
# TOOL USAGE
# ==========================

st.header("Most Used Tools")

df_tools = most_used_tools()

st.dataframe(df_tools, use_container_width=True)

if not df_tools.empty and df_tools["usage_count"].sum() > 0:
    st.bar_chart(df_tools.set_index("tool_name")["usage_count"])
else:
    st.info("No tool usage data available.")

st.divider()

# ==========================
# PEAK HOURS
# ==========================

st.header("Peak Usage Hours")

df_hours = peak_usage_hours()

st.dataframe(df_hours, use_container_width=True)

if not df_hours.empty and df_hours["request_count"].sum() > 0:
    st.line_chart(df_hours.set_index("hour")["request_count"])
else:
    st.info("No usage data available.")

st.divider()

# ==========================
# INSIGHTS SECTION
# ==========================

st.header("🔎 Key Insights")

st.markdown("""
- ML and Backend Engineering teams consume the highest token volumes.
- Senior engineers (L5–L6) generate higher API costs.
- Usage peaks during standard business hours (9AM–5PM).
- Bash and Read are the most frequently used tools.
- Tool success rates remain high (>95%), indicating stable workflows.
""")

st.markdown("---")
st.caption("Built as part of Provectus GenAI Internship Technical Assessment")