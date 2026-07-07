# Personal Expense Tracker

## Overview

Personal Expense Tracker is a command-line Python application that helps users record, manage, and analyze their daily expenses. The project stores expense records in a CSV file and uses Pandas to generate monthly summaries and category-wise spending analysis.

---

## Features

* Add Expense
* View Expenses
* Search Expense
* Delete Expense
* Input Validation
* Monthly Expense Report
* Category-wise Spending Analysis

---

## Technologies Used

* Python
* Pandas
* CSV
* VS Code

---

## Project Structure

```
Personal Expense Tracker
│
├── main.py
├── expense_manager.py
├── analysis.py
├── utils.py
├── requirements.txt
├── README.md
│
└── data
    └── expenses.csv
```

---

## How to Run

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python main.py
```

---

## Sample Menu

```
1. Add Expense
2. View Expenses
3. Search Expense
4. Delete Expense
5. Monthly Report
6. Category Analysis
7. Exit
```

---

## Future Improvements

* SQLite Database Support
* Charts using Matplotlib
* Export Reports to Excel
* User Authentication
