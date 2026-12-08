import sqlite3

# Connect to database
connection = sqlite3.connect("users.db")

cursor = connection.cursor()

# Fetch all user records
cursor.execute("SELECT * FROM users")

records = cursor.fetchall()

# Display total records
print("Total Users:", len(records))

print("\nVerified User Records:")
print("--------------------------------")

for record in records:
    print(record)

# Close connection
connection.close()