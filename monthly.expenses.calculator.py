expenses = []

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category (Food/Rent/Travel/etc): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    })

    print("Expense added successfully.\n")


def view_expenses():
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['date']} | {exp['category']} | ₹{exp['amount']} | {exp['description']}")
    print()


def monthly_summary():
    if not expenses:
        print("No expenses to calculate.\n")
        return

    total = 0
    category_total = {}

    for exp in expenses:
        total += exp["amount"]
        if exp["category"] in category_total:
            category_total[exp["category"]] += exp["amount"]
        else:
            category_total[exp["category"]] = exp["amount"]

    print("\n--- Monthly Expense Summary ---")
    for cat, amt in category_total.items():
        print(f"{cat} : ₹{amt}")

    print(f"\nTotal Monthly Expense: ₹{total}\n")


def main():
    while True:
        print("===== Monthly Expenses Calculator =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            print("Thank you.")
            break
        else:
            print("Invalid choice. Try again.\n")


main()
