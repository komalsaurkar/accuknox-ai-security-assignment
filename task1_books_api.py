
import requests
import sqlite3

# Step 1: Fetch books from API
url = "https://openlibrary.org/search.json?q=python"

response = requests.get(url, timeout=30)

if response.status_code == 200:

    data = response.json()

    # Step 2: Connect to SQLite database
    connection = sqlite3.connect("books.db")

    # Step 3: Create database cursor
    cursor = connection.cursor()

    # Step 4: Create books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            publication_year INTEGER
        )
    """)

    # Step 5: Insert books into database
    for book in data["docs"][:5]:

        title = book.get("title", "Unknown")

        authors = book.get("author_name", ["Unknown"])
        author = authors[0]

        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    # Step 6: Save changes
    connection.commit()

    print("Books saved successfully in SQLite database!")

    # Step 7: Display stored books
    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    print("\nBooks stored in database:\n")

    for book in books:
        print(book)

    # Step 8: Close connection
    connection.close()

else:
    print("API request failed:", response.status_code)
