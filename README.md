Claude Code Telemetry Analytics Platform

An end-to-end data analytics platform for processing and analyzing Claude Code telemetry logs.

Built as part of the Provectus GenAI / Data Engineering Internship Technical Assessment.

---

📌 Overview

This project ingests raw Claude Code telemetry data (JSONL event streams), transforms it into structured relational storage, and produces actionable developer insights through an interactive analytics dashboard.

The system demonstrates:

Data ingestion and normalization

SQL-based storage design

Analytical query development

Interactive visualization

AI-assisted development workflow

The final result is a small analytics platform that converts raw telemetry data into insights about developer behavior and AI tool usage.

---

🏗 Architecture Data Flow

```
Raw Telemetry (JSONL)
        ↓
Parsing & Transformation (Python ingestion layer)
        ↓
SQLite Analytics Database
        ↓
Analytics Queries (SQL + Pandas)
        ↓
Streamlit Dashboard
```

This architecture separates the system into clear layers:

Ingestion layer – parses telemetry event streams

Storage layer – stores structured data in SQLite

Analytics layer – computes usage metrics

Presentation layer – visualizes insights in the dashboard

---

📂 Project Structure
```
provectus/
│
├── generate_fake_data.py        # Synthetic telemetry data generator
│
├── data/                        # Generated dataset
│   ├── telemetry_logs.jsonl
│   └── employees.csv
│
├── storage/
│   └── db.py                    # Database schema & connection
│
├── ingestion/
│   └── parse_logs.py            # Telemetry ingestion pipeline
│
├── analytics/
│   └── metrics.py               # Aggregation & analytics queries
│
├── dashboard/
│   └── app.py                   # Streamlit dashboard
│
├── main.py                      # Pipeline runner
├── requirements.txt             # Project dependencies
└── README.md
```

---

⚙️ Setup Instructions


### 1️⃣ Install dependencies

Install the required Python libraries:

pip install -r requirements.txt

Example `requirements.txt`:

pandas  
streamlit


### 2️⃣ Generate dataset

The repository includes a script that generates synthetic Claude telemetry data.

Run:

python generate_fake_data.py --num-users 30 --num-sessions 500 --days 30 --output-dir data

This will create:

data/telemetry_logs.jsonl  
data/employees.csv  

These files simulate Claude Code telemetry logs and developer metadata.


### 3️⃣ Run ingestion pipeline

Run the main pipeline:

python main.py

This step will:

Create SQLite database (`telemetry_analytics.db`)  
Parse telemetry event streams  
Enrich events with employee metadata  
Store normalized data in database tables  


### 4️⃣ Launch dashboard

Start the Streamlit dashboard:

streamlit run dashboard/app.py

Open in browser:

http://localhost:8501


---

📊 Dashboard Features 

KPI Overview

The dashboard provides a quick summary of system usage:

Total API cost

Total token consumption

Total developer sessions

Total API requests

Analytics Modules




The platform includes several analytical views:

Token usage by engineering practice

Cost distribution by seniority level

Most frequently used developer tools

Tool success rates

Peak usage hours

Interactive Filtering




Users can filter analytics by engineering practice, allowing stakeholders to analyze usage patterns across different engineering teams.

---

📈 Key Insights

Analysis of the telemetry dataset reveals several developer usage patterns:

ML and Backend Engineering teams generate the highest token consumption.

Senior engineers (L5–L6) contribute disproportionately to overall API cost.

Claude usage peaks during standard working hours (9AM–5PM).

Bash and Read are the most frequently used developer tools.

Tool success rates exceed 95%, indicating stable workflows.

These insights demonstrate how telemetry analytics can help organizations understand and optimize AI-assisted development workflows.

---

🧠 AI-First Development Approach

This project was developed using an AI-assisted engineering workflow, aligned with Provectus's AI-first development philosophy.

LLM tools were used to accelerate development, generate initial code structures, and explore different architectural approaches. All AI-generated outputs were manually reviewed, validated, and refined before being included in the final solution.

AI Tools Used

The following AI tools were used during development:

ChatGPT — architecture planning, SQL queries, and dashboard prototyping

Claude — telemetry analytics ideas and code refinement

AI coding assistants (Copilot-style tools) — minor code suggestions and productivity improvements

Key Example Prompts

Below are examples of prompts used during development.

Architecture Design

Example prompt:

Design a simple data analytics architecture for processing telemetry logs from AI coding sessions.
The system should include ingestion, storage, analytics queries, and a dashboard layer.
Use Python and SQLite.

This helped define the layered architecture consisting of ingestion, storage, analytics, and visualization components.

Database Schema Design

Example prompt:

Create a relational database schema for storing telemetry events from AI code sessions.
Each event should store session_id, user email, tool name, tokens used, API cost, and timestamp.

The generated schema was then refined and implemented in storage/db.py.

Analytics Query Generation

Example prompt:

Write SQL queries to compute token usage by engineering practice,
cost distribution by seniority level, and most frequently used developer tools.

The generated queries were reviewed, optimized, and implemented in analytics/metrics.py.

Dashboard Prototyping

Example prompt:

Create a Streamlit dashboard that visualizes analytics metrics such as
token usage by engineering practice, tool usage frequency, and peak usage hours.

This helped accelerate the initial dashboard layout, which was then manually refined.

Validation Strategy

All AI-generated outputs were validated before integration into the project.

Validation steps included:

manual code review

verifying SQL query results against the database

validating ingestion outputs and database records

confirming dashboard metrics match expected telemetry patterns

This process ensured correctness and reliability while still benefiting from AI-assisted development.


🛠 Technical Design Decisions

SQLite was chosen for simplicity and portability.

Normalized schema enables efficient aggregation queries.


Layered architecture separates ingestion, storage, analytics, and visualization.

Streamlit enables rapid development of interactive dashboards.

---

🚀 Optional Enhancements (Future Work)

Potential improvements to the system include:

anomaly detection for abnormal token usage

predictive cost forecasting

real-time telemetry ingestion

REST API for programmatic data access

deployment to a cloud environment

---

👤 Author

Vahag
Provectus GenAI Internship Candidate