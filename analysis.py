import pandas as pd

def monthly_report():

    df = pd.read_csv(
        "data/expenses.csv",
        names=["Date", "Category", "Amount", "Description"]
    )

    df["Date"] = pd.to_datetime(df["Date"])
    df["Amount"] = df["Amount"].astype(float)
    df["Month"] = df["Date"].dt.strftime("%B %Y")

    report = df.groupby("Month")["Amount"].sum()

    print("\n========== Monthly Report ==========\n")

    for month, total in report.items():
        print(f"{month:<15} ₹{total:.2f}")

    print("\n----------------------------")
    print(f"Total Expenses : ₹{df['Amount'].sum():.2f}")

def category_analysis():

    df = pd.read_csv(
        "data/expenses.csv",
        names=["Date", "Category", "Amount", "Description"]
    )

    df["Amount"] = df["Amount"].astype(float)

    report = df.groupby("Category")["Amount"].sum()

    print("\n========== Category Analysis ==========\n")

    for category, total in report.items():
        print(f"{category:<15} ₹{total:.2f}")

    print("\n-----------------------------")

    highest = report.idxmax()
    amount = report.max()

    print(f"\nHighest Spending Category:")
    print(f"{highest} - ₹{amount:.2f}")

    print(f"\nAverage Expense : ₹{df['Amount'].mean():.2f}")
    print(f"Highest Expense : ₹{df['Amount'].max():.2f}")
    print(f"Lowest Expense  : ₹{df['Amount'].min():.2f}")