import sqlite3


connection = sqlite3.connect("job_integrity.db")

connection.execute(
    """
    CREATE TABLE IF NOT EXISTS saved_jobs (
        id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL,
        job_title VARCHAR(200) NOT NULL,
        company_name VARCHAR(200),
        job_description TEXT NOT NULL,
        job_url VARCHAR(1000),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """
)

connection.commit()

print("SAVED JOBS TABLE CREATED SUCCESSFULLY")

connection.close()