from datetime import datetime
from collections import defaultdict
import json
import os

FILE_NAME = "expenses.json"


# Create file if it does not exist
def create_file_if_missing():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)


# Load expenses
def load_expenses():
    create_file_if_missing()

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


# Save expenses
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Display expenses
def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n--- Expense Records ---")

    for item in expenses:
        print("-" * 40)
        print("Date:", item["date"])
        print("Category:", item["category"])
        print("Description:", item["description"])
        print(f"Amount: Rs. {float(item['amount']):.2f}")


# Add expense
def add_expense():
    expenses = load_expenses()

    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Please try again.")

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    while True:
        try:
            amount = float(input("Enter amount (Rs.): "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid amount.")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully!")


# View all expenses
def view_all_expenses():
    expenses = load_expenses()
    display_expenses(expenses)


# Filter expenses
def filter_expenses():
    expenses = load_expenses()

    print("\n--- Filter Expenses ---")
    print("1. Filter by category")
    print("2. Filter by month")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        category = input("Enter category: ").strip().casefold()

        filtered = [
            item for item in expenses
            if item["category"].casefold() == category
        ]

    elif choice == "2":
        while True:
            month = input("Enter month (YYYY-MM): ").strip()

            try:
                datetime.strptime(month, "%Y-%m")
                break
            except ValueError:
                print("Invalid month. Use YYYY-MM.")

        filtered = [
            item for item in expenses
            if item["date"][:7] == month
        ]

    else:
        print("Invalid filter choice.")
        return

    display_expenses(filtered)


# Calculate totals by category
def totals_by_category(expenses):
    totals = defaultdict(float)

    for item in expenses:
        totals[item["category"]] += float(item["amount"])

    return dict(totals)


# Show expense summary
def show_summary():
    expenses = load_expenses()

    print("\n--- Expense Summary ---")

    if not expenses:
        print("No expenses available for summary.")
        return

    totals = totals_by_category(expenses)

    print("\nTotal spending by category:")

    for category, total in sorted(totals.items()):
        print(f"{category:<15} Rs. {total:.2f}")

    grand_total = sum(
        float(item["amount"]) for item in expenses
    )

    biggest = max(
        expenses,
        key=lambda item: float(item["amount"])
    )

    print("-" * 40)
    print(f"Grand Total: Rs. {grand_total:.2f}")

    print(
        f"Biggest Expense: Rs. {float(biggest['amount']):.2f} "
        f"({biggest['description']} - {biggest['category']})"
    )


# Display menu
def show_menu():
    print("\n========================================")
    print("       PERSONAL EXPENSE TRACKER")
    print("========================================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Filter Expenses")
    print("4. Expense Summary")
    print("5. Quit")
    print("========================================")


# Main function
def main():
    create_file_if_missing()

    print("Welcome to Personal Expense Tracker!")

    while True:
        show_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_all_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("Thank you for using Personal Expense Tracker.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1 to 5.")


# Program execution
if __name__ == "__main__":
    main()
