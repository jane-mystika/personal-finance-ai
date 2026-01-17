import csv
import sqlite3

transactions = []
def categorize_transaction(description, amount):
    description = description.lower()

    if amount > 0:
        return "Income"
    elif "zomato" in description:
        return "Food"
    elif "uber" in description:
        return "Transport"
    elif "amazon" in description:
        return "Shopping"
    elif "netflix" in description:
        return "Entertainment"
    else:
        return "Other"


with open("transactions.csv", mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["amount"] = int(row["amount"])
        row["category"] = categorize_transaction(
            row["description"], row["amount"]
        )
        transactions.append(row)

print(transactions)
total_income = 0
total_expense = 0

for t in transactions:
    if t["amount"] > 0:
        total_income += t["amount"]
    else:
        total_expense += t["amount"]

print("Total income:", total_income)
print("Total expense:", total_expense)

category_totals = {}

for t in transactions:
    category = t["category"]
    amount = t["amount"]

    if category not in category_totals:
        category_totals[category] = 0

    category_totals[category] += amount

print("\nCategory-wise totals:")
for category, total in category_totals.items():
    print(category, ":", total)

monthly_summary = {}

for t in transactions:
    date = t["date"]          
    amount = t["amount"]

    parts = date.split("-")
    month_year = parts[1] + "-" + parts[2]   

    if month_year not in monthly_summary:
        monthly_summary[month_year] = {
            "income": 0,
            "expense": 0
        }

    if amount > 0:
        monthly_summary[month_year]["income"] += amount
    else:
        monthly_summary[month_year]["expense"] += amount
print("\nMonthly Summary:")
for month, data in monthly_summary.items():
    print(f"Month: {month}")
    print("  Income:", data["income"])
    print("  Expense:", data["expense"])
expense_groups = {}

for t in transactions:
    desc = t["description"]
    amount = t["amount"]

    if amount < 0:  
        if desc not in expense_groups:
            expense_groups[desc] = []

        expense_groups[desc].append(amount)
subscriptions = []

for desc, amounts in expense_groups.items():
    if len(amounts) > 1:
        if len(set(amounts)) == 1:
            subscriptions.append({
                "name": desc,
                "amount": amounts[0]
            })
print("\nDetected Subscriptions:")
for s in subscriptions:
    print(f"{s['name']} : {s['amount']}")

frequent_expenses = []

for desc, amounts in expense_groups.items():
    if len(amounts) > 1:
        if len(set(amounts)) > 1:
            frequent_expenses.append({
                "name": desc,
                "count": len(amounts),
                "total_spent": sum(amounts)
            })
print("\nFrequent Expenses:")
for f in frequent_expenses:
    print(
        f"{f['name']} → {f['count']} times, total {f['total_spent']}"
    )

conn = sqlite3.connect("finance.db")
cursor = conn.cursor()
cursor.execute("DELETE FROM transactions")

for t in transactions:
    cursor.execute(
        """
        INSERT INTO transactions (date, description, amount, category)
        VALUES (?, ?, ?, ?)
        """,
        (t["date"], t["description"], t["amount"], t["category"])
    )
conn.commit()
conn.close()
print("\nTransactions inserted into database")


