import sqlite3

# connect to database
conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

# fetch all transactions
cursor.execute("SELECT date, description, amount, category FROM transactions")
rows = cursor.fetchall()

print("Transactions from database:\n")
for row in rows:
    print(row)

print("\nMonthly Summary (SQL):\n")

cursor.execute("""
SELECT
    SUBSTR(date, 4, 7) AS month,
    SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) AS income,
    SUM(CASE WHEN amount < 0 THEN amount ELSE 0 END) AS expense
FROM transactions
GROUP BY month
ORDER BY month;
""")

rows = cursor.fetchall()

for month, income, expense in rows:
    print(f"Month: {month}")
    print(f"  Income: {income}")
    print(f"  Expense: {expense}")

print("\nCategory-wise Summary (SQL):\n")

cursor.execute("""
SELECT
    category,
    SUM(amount) AS total_amount
FROM transactions
GROUP BY category
ORDER BY total_amount;
""")

rows = cursor.fetchall()

for category, total in rows:
    print(f"Category: {category}")
    print(f"  Total: {total}")

# close connection
conn.close()
