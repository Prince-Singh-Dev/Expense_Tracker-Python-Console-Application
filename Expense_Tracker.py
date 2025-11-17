import datetime

FILE_NAME = "expenses.txt"


def load_expenses():
    expenses = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                date, category, amount, note = line.strip().split("|")
                expenses.append({
                    "date": date,
                    "category": category,
                    "amount": float(amount),
                    "note": note
                })
    except FileNotFoundError:
        pass
    return expenses



def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        for exp in expenses:
            file.write(f"{exp['date']}|{exp['category']}|{exp['amount']}|{exp['note']}\n")



def add_expense(expenses):
    category = input("Enter category (food/travel/shopping/other): ").capitalize()
    amount = float(input("Enter amount: "))
    note = input("Add a note (optional): ")

    today = datetime.date.today().strftime("%Y-%m-%d")

    expenses.append({
        "date": today,
        "category": category,
        "amount": amount,
        "note": note
    })

    save_expenses(expenses)
    print("\nExpense added successfully!\n")



def view_all_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.\n")
        return

    print("\n---- All Expenses ----")
    for exp in expenses:
        print(f"{exp['date']} - {exp['category']} - ₹{exp['amount']} - {exp['note']}")
    print("-----------------------\n")



def total_spending(expenses):
    total = sum(exp['amount'] for exp in expenses)
    print(f"\nTotal Amount Spent: ₹{total}\n")



def category_wise(expenses):
    if not expenses:
        print("\nNo data to show.\n")
        return

    summary = {}

    for exp in expenses:
        summary[exp['category']] = summary.get(exp['category'], 0) + exp['amount']

    print("\n--- Category-wise Report ---")
    for cat, amt in summary.items():
        print(f"{cat}: ₹{amt}")
    print("----------------------------\n")



def menu():
    expenses = load_expenses()

    while True:
        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spending")
        print("4. Category-wise Spending Report")
        print("5. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all_expenses(expenses)
        elif choice == "3":
            total_spending(expenses)
        elif choice == "4":
            category_wise(expenses)
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    menu()
