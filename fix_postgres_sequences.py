from sqlalchemy import create_engine, text
import os

engine = create_engine(os.environ["DATABASE_URL"])

tables = [
    "users",
    "scans",
    "scam_reports",
    "saved_jobs",
    "employer_jobs",
    "activity_logs"
]

with engine.begin() as conn:
    for table in tables:
        conn.execute(
            text(f"""
                SELECT setval(
                    pg_get_serial_sequence('{table}', 'id'),
                    COALESCE((SELECT MAX(id) FROM {table}), 1),
                    true
                )
            """)
        )
        print(f"{table}: sequence fixed")

print("ALL POSTGRES SEQUENCES FIXED")