import requests
import sqlite3

url = "https://openlibrary.org/search.json?q=python+programming&limit=10"
response = requests.get(url, timeout=15)
response.raise_for_status()
books = response.json()["docs"]

conn = sqlite3.connect("books.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS books (
    id TEXT PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER)""")

for book in books:
    title = book.get("title", "Unknown")
    author = ", ".join(book.get("author_name", ["Unknown"]))
    year = book.get("first_publish_year")

    cur.execute("INSERT OR REPLACE INTO books VALUES (?, ?, ?, ?)",
                (book["key"], title, author, year))

conn.commit()

cur.execute("SELECT title, author, year FROM books ORDER BY year")
for title, author, year in cur.fetchall():
    print(year, "|", title, "|", author)

conn.close()