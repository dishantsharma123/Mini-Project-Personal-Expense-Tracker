import json
import os
from datetime import datetime
from collections import defaultdict

# File to store expenses
FILE_NAME = "expenses.json"

# Load existing expenses
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

# Save expenses to file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)

# Add new expense
def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food, Transport, Entertainment, etc.): ").capitalize()
        date = datetime.now().strftime("%Y-%m-%d")
        
        expense = {"amount": amount, "category": category, "date": date}
        expenses.append(expense)
        save_expenses(expenses)
        print("✅ Expense added successfully!\n")
    except ValueError:
        print("❌ Invalid amount entered.\n")

# View total spending by category
def view_category_summary(expenses):
    category = input("Enter category to check: ").capitalize()
    total = sum(exp["amount"] for exp in expenses if exp["category"] == category)
    print(f"💰 Total spent on {category}: {total}\n")

# View overall spending
def view_total_summary(expenses):
    total = sum(exp["amount"] for exp in expenses)
    print(f"💰 Total overall spending: {total}\n")

# Monthly spending summary
def view_monthly_summary(expenses):
    monthly = defaultdict(float)
    for exp in expenses:
        month = exp["date"][:7]  # YYYY-MM
        monthly[month] += exp["amount"]

    print("\n📊 Monthly Spending Summary:")
    for month, total in monthly.items():
        print(f"{month}: {total}")
    print()

# Main menu
def menu():
    expenses = load_expenses()

    while True:
        print("===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Category Summary")
        print("3. View Total Spending")
        print("4. View Monthly Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_category_summary(expenses)
        elif choice == "3":
            view_total_summary(expenses)
        elif choice == "4":
            view_monthly_summary(expenses)
        elif choice == "5":
            print("👋 Exiting... Your data is saved.")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")

# Run program
if __name__ == "__main__":
    menu()
