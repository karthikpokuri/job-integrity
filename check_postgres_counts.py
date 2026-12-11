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

with engine.connect() as conn:
    print("PRODUCTION POSTGRES COUNTS:\n")

    for table in tables:
        count = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()

        print(f"{table}: {count}")