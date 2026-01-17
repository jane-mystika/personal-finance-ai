import sqlite3

# connect to database
conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

# create transactions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    description TEXT NOT NULL,
    amount INTEGER NOT NULL,
    category TEXT NOT NULL
);
""")

# create subscriptions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS subscriptions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT NOT NULL,
    amount INTEGER NOT NULL,
    UNIQUE(description, amount)
);
""")

def populate_subscriptions():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO subscriptions (description, amount)
    SELECT description, amount
    FROM transactions
    GROUP BY description, amount
    HAVING COUNT(*) > 1 AND amount < 0;
    """)

    conn.commit()
    conn.close()

# populate subscriptions once
populate_subscriptions()

# save table creation changes
conn.commit()
conn.close()

print("Database, tables, and subscriptions set up successfully.")
