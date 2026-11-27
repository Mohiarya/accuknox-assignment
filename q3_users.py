import csv
import sqlite3

conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE)""")

with open("users.csv", newline="", encoding="utf-8-sig") as file:
    for row in csv.DictReader(file):
        name = row["name"].strip()
        email = row["email"].strip().lower()

        
        if name == "" or "@" not in email:
            print("Skipped:", name, email)
            continue

        
        cur.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email))

conn.commit()


for user in cur.execute("SELECT * FROM users"):
    print(user)

conn.close()
