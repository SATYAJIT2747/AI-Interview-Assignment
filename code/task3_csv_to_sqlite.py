# Task 3: read users from a CSV file and insert them into SQLite.
import csv
import re
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)


def read_csv(path):
    good, bad = [], []
    with open(path, newline="", encoding="utf-8") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):  # line 1 is the header
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()
            if not name:
                bad.append((line_no, "empty name"))
            elif not EMAIL_RE.match(email):
                bad.append((line_no, f"invalid email '{email}'"))
            else:
                good.append((name, email))
    return good, bad


def main():
    rows, skipped = read_csv(CSV_FILE)
    conn = sqlite3.connect(DB_FILE)
    try:
        with conn:  # one transaction: all rows go in, or none do
            create_table(conn)
            before = conn.total_changes
            conn.executemany("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", rows)
            inserted = conn.total_changes - before
        print(f"Valid rows: {len(rows)}, inserted: {inserted}, duplicates ignored: {len(rows) - inserted}")
        for line_no, reason in skipped:
            print(f"  skipped line {line_no}: {reason}")

        print("\nUsers table now:")
        for r in conn.execute("SELECT id, name, email FROM users"):
            print(" ", r)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
