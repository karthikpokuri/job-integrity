from sqlalchemy import create_engine, text
import os

engine = create_engine(os.environ["DATABASE_URL"])

with engine.connect() as conn:
    row = conn.execute(
        text("""
            SELECT id, name, email, role, job_integrity_id
            FROM users
            WHERE email = 'admin@gmail.com'
        """)
    ).fetchone()

    print("ADMIN IN PRODUCTION DATABASE:")
    print(row)