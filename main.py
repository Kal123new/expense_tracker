from utils.file_handler import load_expenses, save_expenses, backup_to_csv
from datetime import date
from utils.summary import show_summary
from utils.visuals import show_bar_chart
def show_menu():
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Summary & Budget")
    print("6. Visualize Spending")
    print("7. Exit")
    print("============================")



def add_expense():
        expenses = load_expenses()

        print("\n--- Add New Expense ---")

        user_date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
        if user_date.strip() == "":
           expense_date = str(date.today())
        else:
            expense_date = user_date

        category = input("Enter category (e.g., Food, Rent): ")

        while True:
            try:
                amount = float(input("Enter amount: "))
                break
            except ValueError:
                print("Invalid amount. Please enter a number.") 

        note = input("Enter a note: ")

    
        if not expenses:
            new_id = 1
        else:
            new_id = max(expense["id"] for expense in expenses) + 1

    
        new_expense = {
        "id": new_id,
        "date": expense_date,
        "category": category,
        "amount": amount,
        "note": note
    }

    
        expenses.append(new_expense)
        save_expenses(expenses)
        backup_to_csv(expenses)
        print("Expense added successfully!")



def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\nID | Date       | Category     | Amount   | Note")
    print("-" * 55)

    total_spent = 0

    for expense in expenses:
        print(
            f"{expense['id']:<3}| "
            f"{expense['date']:<10} | "
            f"{expense['category']:<12} | "
            f"{expense['amount']:<8.2f} | "
            f"{expense['note']}"
        )
        total_spent += expense["amount"]

    print("-" * 55)
    print(f"Total records: {len(expenses)}")
    print(f"Total spent: ${total_spent:.2f}")


def edit_expense():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses to edit.")
        return

    try:
        expense_id = int(input("Enter the ID of the expense to edit: "))
    except ValueError:
        print("Invalid ID.")
        return

    
    expense_to_edit = None
    for expense in expenses:
        if expense["id"] == expense_id:
            expense_to_edit = expense
            break

    if expense_to_edit is None:
        print("Expense not found.")
        return

    print("\nPress Enter to keep the current value.\n")

    
    new_date = input(f"New date ({expense_to_edit['date']}): ")
    if new_date.strip() != "":
        expense_to_edit["date"] = new_date

   
    new_category = input(f"New category ({expense_to_edit['category']}): ")
    if new_category.strip() != "":
        expense_to_edit["category"] = new_category

   
    new_amount = input(f"New amount ({expense_to_edit['amount']}): ")
    if new_amount.strip() != "":
        try:
            expense_to_edit["amount"] = float(new_amount)
        except ValueError:
            print("Invalid amount. Keeping old value.")

    
    new_note = input(f"New note ({expense_to_edit['note']}): ")
    if new_note.strip() != "":
        expense_to_edit["note"] = new_note

    save_expenses(expenses)
    backup_to_csv(expenses)
    print("Expense updated successfully!")



def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses to delete.")
        return

    try:
        expense_id = int(input("Enter the ID of the expense to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    
    expense_to_delete = None
    for expense in expenses:
        if expense["id"] == expense_id:
            expense_to_delete = expense
            break

    if expense_to_delete is None:
        print("Expense not found.")
        return

    print("\nYou are about to delete:")
    print(expense_to_delete)

    confirm = input("Are you sure you want to delete this expense? (y/n): ").lower()

    if confirm == "y":
        expenses.remove(expense_to_delete)
        save_expenses(expenses)
        backup_to_csv(expenses)
        print("🗑️ Expense deleted successfully.")
    else:
        print("Deletion cancelled.")


def summary_and_budget():
    expenses = load_expenses()
    show_summary(expenses)


def visualize_spending():
    expenses = load_expenses()

    if not expenses:
        print("No expenses to visualize.")
        return

    print("\nVisualize Spending By:")
    print("1. Category")
    print("2. Date")

    choice = input("Choose an option (1 or 2): ")

    if choice == "1":
        show_bar_chart(expenses, group_by="category")
    elif choice == "2":
        show_bar_chart(expenses, group_by="date")
    else:
        print("Invalid choice.")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            edit_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            summary_and_budget()
        elif choice == "6":
            visualize_spending()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")

if __name__ == "__main__":
    main()