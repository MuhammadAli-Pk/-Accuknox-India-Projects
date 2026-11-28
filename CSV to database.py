import csv
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"

# ==========================================
# 1. READ & CLEAN DATA FROM users.csv
# ==========================================
clean_users = []

with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row.get("name", "").strip()
        email = row.get("email", "").strip()

        if name and email:
            clean_users.append((name, email))

# ==========================================
# 2. INSERT INTO SQLITE (NO DUPLICATE EMAILS)
# ==========================================
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
""")

inserted_count = 0
for name, email in clean_users:
    cursor.execute(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )
    inserted_count += cursor.rowcount

conn.commit()
print(f"Imported {inserted_count} new users (skipped {len(clean_users) - inserted_count} duplicates).\n")

# ==========================================
# 3. QUERY & DISPLAY SAVED USERS
# ==========================================
cursor.execute("SELECT id, name, email FROM users")
rows = cursor.fetchall()
conn.close()

print(f"{'ID':<4} | {'Name':<20} | {'Email'}")
print("-" * 55)

for user_id, name, email in rows:
    print(f"{user_id:<4} | {name:<20} | {email}")