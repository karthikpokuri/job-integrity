import sqlite3
from sqlalchemy import create_engine, inspect
import os

sqlite_conn = sqlite3.connect("job_integrity.db")

sqlite_tables = [
    "users",
    "scans",
    "scam_reports",
    "saved_jobs",
    "employer_jobs",
    "activity_logs"
]

pg_engine = create_engine(os.environ["DATABASE_URL"])
pg_inspector = inspect(pg_engine)

for table in sqlite_tables:
    print(f"\n=== {table} ===")

    local_columns = [
        row[1]
        for row in sqlite_conn.execute(
            f"PRAGMA table_info({table})"
        ).fetchall()
    ]

    production_columns = [
        column["name"]
        for column in pg_inspector.get_columns(table)
    ]

    print("LOCAL      :", local_columns)
    print("PRODUCTION :", production_columns)

sqlite_conn.close()