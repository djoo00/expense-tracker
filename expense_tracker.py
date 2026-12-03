expenses = []


def add_expense():
    name = input("Expense name: ").strip()
    if name == "":
        print("Error: the name cannot be empty.")
        return
    amount = input("Amount: ").strip()
    try:
        value = float(amount)
    except ValueError:
        print("Error: please enter a valid number.")
        return
    expenses.append({"name": name, "amount": value})
    print("Expense added.")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['name']} : {e['amount']:.2f} DT")


def show_total():
    total = sum(e["amount"] for e in expenses)
    print(f"Total: {total:.2f} DT")


def delete_expense():
    view_expenses()
    if len(expenses) == 0:
        return
    choice = input("Number of the expense to delete: ").strip()
    if not choice.isdigit() or not 1 <= int(choice) <= len(expenses):
        print("Error: this expense does not exist.")
        return
    removed = expenses.pop(int(choice) - 1)
    print(f"Expense '{removed['name']}' deleted.")


def show_average():
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    average = sum(e["amount"] for e in expenses) / len(expenses)
    print(f"Average: {average:.2f} DT")


def main():
    while True:
        print("\n===== SMART PERSONAL EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")
        choice = input("Your choice: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_average()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
