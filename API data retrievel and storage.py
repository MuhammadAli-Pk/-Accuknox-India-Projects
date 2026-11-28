import sqlite3
import requests

# 1. FETCH LIVE DATA FROM THE API
url = "https://openlibrary.org/search.json"
params = {
    "q": "python programming",
    "fields": "title,author_name,first_publish_year",
    "limit": 10
}

response = requests.get(url, params=params, timeout=10)
response.raise_for_status()
books = response.json().get("docs", [])


# 2. STORE IN SQLITE

conn = sqlite3.connect("books.db")
cursor = conn.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT,
        publication_year INTEGER,
        UNIQUE(title, author)
    )
""")

inserted_count = 0
for book in books:
    title = book.get("title", "Unknown Title")
    author = ", ".join(book.get("author_name", ["Unknown Author"]))
    year = book.get("first_publish_year")

   
    cursor.execute(
        "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, author, year)
    )
    inserted_count += cursor.rowcount

conn.commit()
print(f"Added {inserted_count} new books (skipped {len(books) - inserted_count} duplicates).\n")


# 3. DISPLAY ALL SAVED BOOKS FROM DATABASE

cursor.execute("SELECT id, title, author, publication_year FROM books")
rows = cursor.fetchall()
conn.close()

print(f"{'ID':<4} | {'Title':<32} | {'Author':<24} | {'Year'}")
print("-" * 72)

for book_id, title, author, year in rows:
    year_text = str(year) if year is not None else "N/A"
    print(f"{book_id:<4} | {title[:32]:<32} | {author[:24]:<24} | {year_text}")