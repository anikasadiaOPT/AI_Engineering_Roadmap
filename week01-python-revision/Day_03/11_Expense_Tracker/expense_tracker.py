import json
import helpers
file = "week01-python-revision/Day_03/11_Expense_Tracker/expenses.json"

def load_expenses():
    try:
        with open(file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: The expenses file is corrupted. Starting with an empty list.")
        return []

def save_expenses(expenses):
    try:
        with open(file, 'w') as f:
            json.dump(expenses, f, indent=2)
    except Exception as e:
        print(f"Error saving expenses: {e}")
    
def add_expense(expenses):
    date = input("Enter the date of the expense (YYYY-MM-DD): ").strip()
    category = input("Enter a category for the expense: ").strip()
    amount = helpers.get_float("Enter the amount of the expense: ", 0.01)
    id = len(expenses) + 1
    expenses.append({"id": id, "date": date, "category": category, "amount": amount})
    save_expenses(expenses)

def list_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    print("Expenses:")
    print("-" * 40)
    grand_total = 0
    for expense in expenses:
        print(f"{expense['id']:<4} {expense['date']:<12} {expense['category']:<12} {expense['amount']:>8.2f}")
        grand_total += expense['amount']
    print(f"\nGrand Total: {grand_total:>8.2f}")

def totals_by_category(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    category_totals = {}
    for expense in expenses:
        category = expense['category']
        amount = expense['amount']
        category_totals[category] = category_totals.get(category, 0) + amount

    print("Totals by Category:")
    print("-" * 30)
    for category, total in sorted(category_totals.items(), key = lambda x: x[1],reverse = True):
        print(f"{category:<14} {total:>10.2f}")
    print("-" * 24)
    print(f"{'ALL':<14}{sum(category_totals.values()):>10.2f}")

def delete_expense(expenses):
    if not expenses:
        print("No expenses recorede.")
        return 
    expences = list_expenses(expenses)
    id = helpers.get_int("Enter the ID of the expense to delete: ", 1, len(expenses))
    for expense in expenses:
        if expense['id'] == id:
            expenses.remove(expense)
            save_expenses(expenses)
            print(f"Expense with ID {id} has been deleted.")
            return
def main():
    expenses = load_expenses()
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. List Expenses")
        print("3. Totals by Category")
        print("4. Delete Expense")
        print("5. Exit")
        choice = helpers.get_int("Choose an option (1-5): ", 1, 5)
        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            list_expenses(expenses)
        elif choice == 3:
            totals_by_category(expenses)
        elif choice == 4:
            delete_expense(expenses)
        elif choice == 5:
            print("Exiting the Expense Tracker. Goodbye!")
            break

if __name__ == "__main__":
    main()