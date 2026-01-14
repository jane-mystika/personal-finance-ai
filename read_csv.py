import csv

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



