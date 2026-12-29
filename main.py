import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense(expenses):
    try:
        amount = float(input("Enter amount (₹): "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (Food/Travel/Study/Other): ").strip().title()
    note = input("Short description: ").strip()
    date = datetime.now().strftime("%Y-%m-%d")

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    })
    save_expenses(expenses)
    print(f"Added ₹{amount:.2f} under '{category}'.\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    print("\n--- All Expenses ---")
    for idx, exp in enumerate(expenses, start=1):
        print(f"{idx}. [{exp['date']}] {exp['category']} - ₹{exp['amount']:.2f} ({exp['note']})")
    print()


def view_summary(expenses):
    if not expenses:
        print("No expenses to summarize.\n")
        return
    total = 0.0
    by_category = {}
    for exp in expenses:
        total += exp["amount"]
        cat = exp["category"]
        by_category[cat] = by_category.get(cat, 0.0) + exp["amount"]

    print("\n--- Expense Summary ---")
    print(f"Total Spent: ₹{total:.2f}")
    for cat, amt in by_category.items():
        print(f"  - {cat}: ₹{amt:.2f}")
    print()


def main():
    expenses = load_expenses()
    while True:
        print("=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary by Category")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
