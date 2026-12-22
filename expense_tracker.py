import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    try:
        with open(FILE, "r", newline="", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Read all expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Save a new expense
def save_expense(expense):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)


# Add expense
def add_expense():
    print("\n--- Add New Expense ---")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

    while True:
        category = input("Enter category (Food/Travel/Study/Bills/Fun): ").strip()

        if category:
            category = category.title()
            break

        print("Category cannot be empty.")

    while True:
        description = input("Enter description: ").strip()

        if description:
            break

        print("Description cannot be empty.")

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount > 0:
                break

            print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# Display expenses
def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\nDate        Category    Description          Amount")
    print("-" * 60)

    for expense in expenses:
        print(
            f"{expense['date']:<12}"
            f"{expense['category']:<12}"
            f"{expense['description']:<21}"
            f"Rs. {float(expense['amount']):.2f}"
        )


# View all expenses
def view_expenses():
    print("\n--- All Expenses ---")

    expenses = load_expenses()
    display_expenses(expenses)


# Filter expenses
def filter_expenses():
    print("\n--- Filter Expenses ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    expenses = load_expenses()

    if choice == "1":
        category = input("Enter category: ").strip()

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

        display_expenses(filtered)

    elif choice == "2":
        while True:
            month = input("Enter month (YYYY-MM): ")

            try:
                datetime.strptime(month, "%Y-%m")
                break
            except ValueError:
                print("Invalid month! Use YYYY-MM.")

        filtered = [
            expense for expense in expenses
            if expense["date"].startswith(month)
        ]

        display_expenses(filtered)

    else:
        print("Invalid choice!")


# Display expense summary
def expense_summary():
    print("\n--- Expense Summary ---")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available for summary.")
        return

    category_totals = defaultdict(float)
    grand_total = 0

    for expense in expenses:
        amount = float(expense["amount"])
        category_totals[expense["category"]] += amount
        grand_total += amount

    print("\nCategory-wise Expenses:")

    for category, total in category_totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print(f"\nGrand Total: Rs. {grand_total:.2f}")

    biggest = max(expenses, key=lambda x: float(x["amount"]))

    print("\nBiggest Single Expense:")
    print(f"Date: {biggest['date']}")
    print(f"Category: {biggest['category']}")
    print(f"Description: {biggest['description']}")
    print(f"Amount: Rs. {float(biggest['amount']):.2f}")


# Main menu
def main():
    create_file()

    while True:
        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
