import csv
import os
from datetime import datetime
import pandas as pd

FILE_NAME = "expenses.csv"

def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense(category: str, amount: float, description: str):
    date_str = datetime.now().strftime("%Y-%m-%d")
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date_str, category.title(), amount, description])
    print(f"Added: {category.title()} - ₹{amount:.2f} ({description})")

def show_summary():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return
    df = pd.read_csv(FILE_NAME)
    if df.empty:
        print("No expenses recorded yet.")
        return
    print("\n--- Spending Summary by Category ---")
    summary = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
    print(summary.to_string())
    print(f"\nTotal Spent: ₹{df['Amount'].sum():.2f}\n")

def main():
    init_file()
    while True:
        print("\n1. Add Expense  |  2. View Summary  |  3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            category = input("Category (e.g., Food, Travel, Bills): ").strip()
            try:
                amount = float(input("Amount: ").strip())
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue
            description = input("Short description: ").strip()
            add_expense(category, amount, description)
        elif choice == "2":
            show_summary()
        elif choice == "3":
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
