import json
import csv
from storage.db import get_connection


def load_employee_metadata():
    employees = {}
    with open("data/employees.csv", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            employees[row["email"]] = {
                "practice": row["practice"],
                "level": row["level"]
            }
    return employees


def ingest_logs():
    employees = load_employee_metadata()
    conn = get_connection()
    cursor = conn.cursor()

    inserted = 0
    skipped = 0

    try:
        with open("data/telemetry_logs.jsonl") as f:
            for line in f:
                try:
                    batch = json.loads(line)
                except json.JSONDecodeError:
                    skipped += 1
                    continue

                for log in batch.get("logEvents", []):
                    try:
                        event = json.loads(log["message"])
                    except (KeyError, json.JSONDecodeError):
                        skipped += 1
                        continue

                    body = event.get("body")
                    attrs = event.get("attributes", {})

                    email = attrs.get("user.email")
                    session_id = attrs.get("session.id")
                    timestamp = attrs.get("event.timestamp")

                    # Basic validation
                    if not email or not session_id:
                        skipped += 1
                        continue

                    practice = employees.get(email, {}).get("practice")
                    level = employees.get(email, {}).get("level")

                    if body == "claude_code.api_request":
                        try:
                            cursor.execute("""
                                INSERT INTO api_requests
                                (session_id, user_email, practice, level, timestamp, model,
                                 input_tokens, output_tokens, cost_usd, duration_ms)
                                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """, (
                                session_id,
                                email,
                                practice,
                                level,
                                timestamp,
                                attrs.get("model"),
                                int(attrs.get("input_tokens", 0)),
                                int(attrs.get("output_tokens", 0)),
                                float(attrs.get("cost_usd", 0)),
                                int(attrs.get("duration_ms", 0)),
                            ))
                            inserted += 1
                        except Exception:
                            skipped += 1

                    elif body == "claude_code.tool_result":
                        try:
                            cursor.execute("""
                                INSERT INTO tool_results
                                (session_id, user_email, tool_name, success, duration_ms, timestamp)
                                VALUES (?, ?, ?, ?, ?, ?)
                            """, (
                                session_id,
                                email,
                                attrs.get("tool_name"),
                                1 if attrs.get("success") == "true" else 0,
                                int(attrs.get("duration_ms", 0)),
                                timestamp,
                            ))
                            inserted += 1
                        except Exception:
                            skipped += 1

                    elif body == "claude_code.user_prompt":
                        try:
                            cursor.execute("""
                                INSERT INTO user_prompts
                                (session_id, user_email, prompt_length, timestamp)
                                VALUES (?, ?, ?, ?)
                            """, (
                                session_id,
                                email,
                                int(attrs.get("prompt_length", 0)),
                                timestamp,
                            ))
                            inserted += 1
                        except Exception:
                            skipped += 1

        conn.commit()

    except FileNotFoundError:
        print("❌ Telemetry file not found in data/ folder.")
        return

    finally:
        conn.close()

    print(f"✅ Inserted records: {inserted}")
    print(f"⚠ Skipped malformed records: {skipped}")