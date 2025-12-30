import csv
import os

FILE_NAME = "expenses.csv"

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category (Food/Travel/Study/etc): ")
    amount = float(input("Enter amount: "))

    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Category", "Amount"])
        writer.writerow([date, category, amount])

    print("✅ Expense added successfully\n")

def view_expenses():
    if not os.path.isfile(FILE_NAME):
        print("❌ No expenses found\n")
        return
    total = 0
    print("\n--- Expense List ---")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            print(row)
            total += float(row[2])
    print("Total Expense:", total, "\n")
def main():
    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("👋 Exiting program")
            break
        else:
            print("❌ Invalid choice\n")

main()
