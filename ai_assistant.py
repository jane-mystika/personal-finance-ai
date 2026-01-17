import sqlite3
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def detect_intent(question: str):
    q = question.lower()

    if "december" in q and "expensive" in q:
        return "december_expense_explanation"

    if "subscription" in q:
        return "subscription_check"
    
    
    if "shopping" in q and "spend" in q:
        return "shopping_total"
    
    if "most" in q and "spend" in q and "last month" in q:
        return "top_spend_last_month"
    
    if "food" in q and "spend" in q:
        return "food_total"




    return None



def get_december_summary():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) AS income,
        SUM(CASE WHEN amount < 0 THEN amount ELSE 0 END) AS expense
    FROM transactions
    WHERE SUBSTR(date, 4, 7) = '12-2024';
    """)

    income, expense = cursor.fetchone()

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM transactions
    WHERE SUBSTR(date, 4, 7) = '12-2024'
      AND amount < 0
    GROUP BY category;
    """)

    category_rows = cursor.fetchall()

    conn.close()

    return income, expense, category_rows

def build_context(income, expense, categories):
    context = []
    context.append("Month: December 2024")
    context.append(f"Total income: {income}")
    context.append(f"Total expense: {expense}")
    context.append("Category breakdown:")

    for cat, total in categories:
        context.append(f"- {cat}: {total}")

    return "\n".join(context)

def build_prompt(context, question):
    return f"""
You are a personal finance assistant.

All monetary values are in Indian Rupees (INR).
Use the ₹ symbol when referring to amounts.

You must answer ONLY using the information provided in the context.
Do NOT make assumptions.
Do NOT invent numbers.
Do NOT provide financial advice or predictions.

If the context does not contain enough information,
respond with: "I don’t have enough data to answer that."

Your role is to clearly explain the data in simple, human-friendly language.

Context:
{context}

User Question:
{question}
""".strip()


def call_llm(prompt: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )
    return response.choices[0].message.content.strip()



def main():
    question = input("Ask a finance question: ")
    response = answer_question(question)
    print("\nAI Response:\n")
    print(response)


def answer_question(question: str):
    intent = detect_intent(question)

    if intent == "december_expense_explanation":
        income, expense, categories = get_december_summary()
        context = build_context(income, expense, categories)
        prompt = build_prompt(context, question)
        return call_llm(prompt)

    elif intent == "subscription_check":
        conn = sqlite3.connect("finance.db")
        cursor = conn.cursor()
        cursor.execute("SELECT description, amount FROM subscriptions;")
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            return "No subscriptions detected."

        context = "Subscriptions detected:\n"
        for desc, amt in rows:
            context += f"- {desc}: {amt}\n"

        prompt = build_prompt(context, question)
        return call_llm(prompt)

    elif intent == "shopping_total":
        conn = sqlite3.connect("finance.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT SUM(amount) FROM transactions WHERE category = 'Shopping';"
        )
        total = cursor.fetchone()[0]
        conn.close()

        context = f"Total shopping expense: {total}"
        prompt = build_prompt(context, question)
        return call_llm(prompt)

    elif intent == "food_total":
        conn = sqlite3.connect("finance.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT SUM(amount) FROM transactions WHERE category = 'Food';"
        )
        total = cursor.fetchone()[0]
        conn.close()

        context = f"Total food expense: {total}"
        prompt = build_prompt(context, question)
        return call_llm(prompt)

    elif intent == "top_spend_last_month":
        conn = sqlite3.connect("finance.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT SUBSTR(date, 4, 7)
        FROM transactions
        ORDER BY date DESC
        LIMIT 1;
        """)
        month = cursor.fetchone()[0]

        cursor.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE SUBSTR(date, 4, 7) = ?
          AND amount < 0
        GROUP BY category
        ORDER BY SUM(amount) ASC
        LIMIT 1;
        """, (month,))

        category, total = cursor.fetchone()
        conn.close()

        context = (
            f"Month: {month}\n"
            f"Highest spending category: {category}\n"
            f"Total spent: {total}"
        )

        prompt = build_prompt(context, question)
        return call_llm(prompt)

    else:
        return (
            "I can help with:\n"
            "- Why was December expensive?\n"
            "- Do I have any subscriptions?\n"
            "- How much did I spend on shopping?\n"
            "- How much did I spend on food?\n"
            "- What did I spend the most on last month?"
        )


if __name__ == "__main__":
    main()

