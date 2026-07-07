from datetime import datetime

VALID_CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Health",
    "Education",
    "Entertainment",
    "Other"
]


def validate_date():
    while True:
        date = input("Enter Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date format!")


def validate_amount():
    while True:
        amount = input("Enter Amount: ")
        try:
            amount = float(amount)
            if amount > 0:
                return amount
            print("Amount must be greater than 0.")
        except ValueError:
            print("Invalid amount!")


def validate_category():
    while True:
        print("\nCategories:")
        print(", ".join(VALID_CATEGORIES))

        category = input("Enter Category: ").title()

        if category in VALID_CATEGORIES:
            return category

        print("Invalid category!")