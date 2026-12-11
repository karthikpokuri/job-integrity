import sqlite3

conn = sqlite3.connect("job_integrity.db")

tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
).fetchall()

print("LOCAL SQLITE TABLES:")
print(tables)

conn.close()