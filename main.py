 
from expense_manager import add_expense, view_expenses, search_expense,delete_expense

from analysis import monthly_report, category_analysis

def display_menu():
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Monthly Report")
    print("6. Category Analysis")
    print("7. Exit")


while True:
    display_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
     search_expense()
    
    elif choice =="4":
     delete_expense()

    elif choice == "5":
        monthly_report()
    
    elif choice == "6":
        category_analysis()
    

    elif choice == "7":

        print("Thank you for using Personal Expense Tracker.")
        break

    else:
        print("Invalid choice! Please try again.")