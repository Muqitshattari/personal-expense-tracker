from utils import validate_date, validate_amount, validate_category
import csv


def add_expense():
    date = validate_date()
    category = validate_category()
    amount = validate_amount()

    description = input("Enter Description: ")

    with open("data/expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense saved successfully!")

    print("\nExpense Details")
    print("Date:", date)
    print("Category:", category)
    print("Amount:", amount)
    print("Description:", description)
    


def view_expenses():
    with open("data/expenses.csv", "r") as file:
        reader = csv.reader(file)

        print("\n========== Expense List ==========")
        print(f"{'Date':<15}{'Category':<15}{'Amount':<10}{'Description'}")
        print("-" * 55)

        for row in reader:
             print(f"{row[0]:<15}{row[1]:<15}{row[2]:<10}{row[3]}")


def search_expense():
    search = input("Enter category to search: ")

    with open("data/expenses.csv", "r") as file:
        reader = csv.reader(file)

        print("\n========== Search Results ==========")
        print(f"{'Date':<15}{'Category':<15}{'Amount':<10}{'Description'}")
        print("-" * 55)

        found = False

        for row in reader:
            if row[1].lower() == search.lower():
                print(f"{row[0]:<15}{row[1]:<15}{row[2]:<10}{row[3]}")
                found = True

        if not found:
            print("No expenses found.")

def delete_expense():
    delete_date = input("Enter date to delete (YYYY-MM-DD): ")

    rows = []
    deleted = False

    # Read all rows
    with open("data/expenses.csv", "r") as file:
        reader = csv.reader(file)

        for row in reader:
            # row[0] contains the Date
            if row[0] != delete_date:
                rows.append(row)
            else:
                print("\nExpense Found:")
                print(f"Date        : {row[0]}")
                print(f"Category    : {row[1]}")
                print(f"Amount      : {row[2]}")
                print(f"Description : {row[3]}")

                confirm = input("\nDo you want to delete this expense? (Y/N): ")

                if confirm.lower() == "y":
                    deleted = True
                else:
                    rows.append(row)

    # Write the remaining rows back
    with open("data/expenses.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    if deleted:
        print("\nExpense deleted successfully!")
    else:
        print("\nNo expense deleted.")