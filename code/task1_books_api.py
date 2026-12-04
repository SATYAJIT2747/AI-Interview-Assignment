# Task 1: fetch books from a REST API, store them in SQLite, and display them.
# API used: Open Library search API (free, no key needed)
import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_FILE = "books.db"


def fetch_books(query="python programming", limit=10):
    params = {"q": query, "limit": limit, "fields": "title,author_name,first_publish_year"}
    try:
        resp = requests.get(API_URL, params=params, timeout=15)
        resp.raise_for_status()
    except requests.RequestException as e:
        print("Could not reach the API:", e)
        return []

    books = []
    for item in resp.json().get("docs", []):
        books.append({
            "title": item.get("title", "Unknown"),
            # some books have many authors, I join them into one string
            "author": ", ".join(item.get("author_name", ["Unknown"])),
            "year": item.get("first_publish_year"),   # can be missing -> NULL
        })
    return books


def save_books(books):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER,
            UNIQUE(title, author)
        )
    """)
    # INSERT OR IGNORE so running the script twice does not create duplicates
    cur.executemany(
        "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        [(b["title"], b["author"], b["year"]) for b in books],
    )
    conn.commit()
    print(f"Inserted {cur.rowcount if cur.rowcount > 0 else 0} new rows")
    conn.close()


def show_books():
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute(
        "SELECT id, title, author, publication_year FROM books ORDER BY publication_year"
    ).fetchall()
    conn.close()

    print(f"\n{'ID':<4}{'Title':<40}{'Author':<28}{'Year'}")
    print("-" * 78)
    for r in rows:
        print(f"{r[0]:<4}{r[1][:38]:<40}{(r[2] or '')[:26]:<28}{r[3] or '-'}")


if __name__ == "__main__":
    books = fetch_books()
    print("Fetched", len(books), "books from the API")
    save_books(books)
    show_books()
