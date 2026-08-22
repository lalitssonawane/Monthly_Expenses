import sqlite3
from pathlib import Path


# Current project folder
BASE_DIR = Path(__file__).resolve().parent

# Database location
DATABASE = BASE_DIR / "expense.db"


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():

    with get_db() as db:

        # Expense table
        db.execute("""
            CREATE TABLE IF NOT EXISTS expense (
                expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
                expense_name TEXT NOT NULL,
                expense_amount REAL NOT NULL CHECK(expense_amount > 0),
                expense_category TEXT NOT NULL,
                expense_date TEXT NOT NULL
            )
        """)

        # Salary table
        db.execute("""
            CREATE TABLE IF NOT EXISTS salary (
                salary_id INTEGER PRIMARY KEY AUTOINCREMENT,
                salary_amount REAL NOT NULL CHECK(salary_amount >= 0),
                salary_month TEXT NOT NULL UNIQUE
            )
        """)

        db.commit()


# Add expense
def add_expense(name, amount, category, expense_date):

    with get_db() as db:

        db.execute("""
            INSERT INTO expense (
                expense_name,
                expense_amount,
                expense_category,
                expense_date
            )
            VALUES (?, ?, ?, ?)
        """, (
            name,
            amount,
            category,
            expense_date
        ))

        db.commit()


# Add or update salary
def save_salary(amount, month):

    with get_db() as db:

        db.execute("""
            INSERT INTO salary (
                salary_amount,
                salary_month
            )
            VALUES (?, ?)

            ON CONFLICT(salary_month)
            DO UPDATE SET salary_amount = excluded.salary_amount
        """, (
            amount,
            month
        ))

        db.commit()


# Get salary
def get_salary(month):

    with get_db() as db:

        result = db.execute("""
            SELECT salary_amount
            FROM salary
            WHERE salary_month = ?
        """, (month,)).fetchone()

        if result:
            return result["salary_amount"]

        return 0


# Get all expenses
def get_expenses():

    with get_db() as db:

        return db.execute("""
            SELECT *
            FROM expense
            ORDER BY expense_date DESC,
                     expense_id DESC
        """).fetchall()