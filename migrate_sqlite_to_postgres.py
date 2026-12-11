import sqlite3
import os
from sqlalchemy import create_engine, text

SQLITE_DB = "job_integrity.db"
POSTGRES_URL = os.environ["DATABASE_URL"]

sqlite_conn = sqlite3.connect(SQLITE_DB)
sqlite_conn.row_factory = sqlite3.Row

pg_engine = create_engine(POSTGRES_URL)

tables = [
    "users",
    "scans",
    "scam_reports",
    "saved_jobs",
    "employer_jobs",
    "activity_logs"
]

with pg_engine.begin() as pg_conn:

    for table in tables:
        rows = sqlite_conn.execute(
            f"SELECT * FROM {table}"
        ).fetchall()

        if not rows:
            print(f"{table}: no data")
            continue

        columns = rows[0].keys()

        column_list = ", ".join(columns)
        value_list = ", ".join(f":{column}" for column in columns)

        sql = text(
            f"INSERT INTO {table} ({column_list}) "
            f"VALUES ({value_list})"
        )

        data = []

        for row in rows:
            item = dict(row)

            if table == "users":
                item["safety_alerts"] = bool(item["safety_alerts"])
                item["analysis_updates"] = bool(item["analysis_updates"])

            data.append(item)

        pg_conn.execute(sql, data)

        print(f"{table}: migrated {len(rows)} rows")

sqlite_conn.close()

print("\nMIGRATION COMPLETE")
