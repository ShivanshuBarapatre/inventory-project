import json
import sqlite3

# Database file
DB = "database.db"

def migrate():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    # Create tables
    cur.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL,
        category_id INTEGER,
        FOREIGN KEY(category_id) REFERENCES categories(id)
    )
    """)

    # Load JSON files
    with open("categories.json", "r") as f:
        categories = json.load(f)

    with open("inventory.json", "r") as f:
        products = json.load(f)

    # Insert categories
    for cat in categories:
        cur.execute("INSERT OR REPLACE INTO categories VALUES (?, ?, ?)",
                    (cat["id"], cat["name"], cat["description"]))

    # Insert products
    for p in products:
        cur.execute("INSERT OR REPLACE INTO products VALUES (?, ?, ?, ?, ?)",
                    (p["id"], p["name"], p["price"], p["stock"], p["category_id"]))

    conn.commit()
    conn.close()
    print("Migration complete!")

if __name__ == "__main__":
    migrate()
