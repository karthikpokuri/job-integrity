from sqlalchemy import create_engine, inspect
import os

engine = create_engine(os.environ["DATABASE_URL"])
inspector = inspect(engine)

print("PRODUCTION POSTGRES TABLES:")
print(inspector.get_table_names())
