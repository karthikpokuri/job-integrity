import sqlite3

conn = sqlite3.connect("job_integrity.db")

tables = [
    "users",
    "scans",
    "scam_reports",
    "saved_jobs",
    "employer_jobs",
    "activity_logs"
]

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]
    print(f"{table}: {count}")

conn.close()