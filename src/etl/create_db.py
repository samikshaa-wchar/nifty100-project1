import sqlite3
import os

DB_PATH = "db/nifty100.db"
SCHEMA_PATH = "db/schema.sql"


def create_database():
    os.makedirs("db", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema = f.read()

    print("Executing schema...")
    cursor.executescript(schema)

    conn.commit()
    conn.close()

    print("DB created successfully")


if __name__ == "__main__":
    create_database()