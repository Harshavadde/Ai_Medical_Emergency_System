from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/medical_platform"

engine = create_engine(DATABASE_URL)

connection = engine.connect()

print("PostgreSQL Connected Successfully!")