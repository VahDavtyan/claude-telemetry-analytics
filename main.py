from storage.db import create_tables
from ingestion.parse_logs import ingest_logs

if __name__ == "__main__":
    print("Creating tables...")
    create_tables()

    print("Ingesting telemetry logs...")
    ingest_logs()

    print("Done.")