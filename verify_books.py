
import sqlite3

# Connect to existing database
connection = sqlite3.connect("books.db")

cursor = connection.cursor()

# Retrieve all books
cursor.execute("SELECT * FROM books")

books = cursor.fetchall()

print("========== BOOK DATABASE ==========")

if books:
    for book in books:
        print("ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("Publication Year:", book[3])
        print("----------------------------------")
else:
    print("No books found in database.")

print("Total Books:", len(books))

connection.close()
