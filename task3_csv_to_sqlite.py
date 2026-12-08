import csv
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("users.db")

# Create cursor
cursor = connection.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

# Read CSV file
with open("users.csv", "r", newline="", encoding="utf-8") as file:

    csv_reader = csv.DictReader(file)

    # Insert CSV records into database
    for row in csv_reader:
        cursor.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            (row["name"], row["email"])
        )

# Save changes
connection.commit()

print("CSV data inserted into SQLite successfully!")

# Display inserted records
cursor.execute("SELECT * FROM users")

records = cursor.fetchall()

print("\nUSER RECORDS")
print("--------------------------------")

for record in records:
    print("ID:", record[0])
    print("Name:", record[1])
    print("Email:", record[2])
    print("--------------------------------")

# Close connection
connection.close()