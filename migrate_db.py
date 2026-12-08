
import sqlite3

connection = sqlite3.connect("service_desk.db")
cursor = connection.cursor()

columns = {
    "category": "VARCHAR(30)",
    "priority": "VARCHAR(20)",
    "assigned_team": "VARCHAR(50)",
    "reasoning": "TEXT"
}

existing_columns = {
    row[1] for row in cursor.execute("PRAGMA table_info(tickets)")
}

for column, data_type in columns.items():
    if column not in existing_columns:
        cursor.execute(
            f"ALTER TABLE tickets ADD COLUMN {column} {data_type}"
        )
        print(f"Added column: {column}")
    else:
        print(f"Already exists: {column}")

connection.commit()
connection.close()

print("Database migration completed!")
