from datetime import date
from flask import Flask, request, redirect, render_template

from database import get_db, init_db, save_salary, get_salary

app = Flask(__name__)


# =========================================================
# EXPENSE CATEGORIES
# =========================================================

CATEGORIES = [
    "Food",
    "Travel",
    "Health",
    "Shopping",
    "Bills",
    "Education",
    "Entertainment",
    "Rent",
    "Groceries",
    "Misc",
]


# =========================================================
# INITIALIZE DATABASE
# =========================================================

# IMPORTANT:
# Vercel imports this file instead of running it directly.
# Therefore database initialization must happen here.
try:
    init_db()
except Exception as e:
    print("Database initialization error:", e)


# =========================================================
# HOME / DASHBOARD
# =========================================================


@app.get("/")
def index():

    # -----------------------------------------------------
    # SELECTED MONTH
    # -----------------------------------------------------

    selected_month = request.args.get("month", date.today().strftime("%Y-%m"))

    # Validate month format
    try:
        year, month = selected_month.split("-")

        if len(year) != 4 or len(month) != 2:
            raise ValueError

        int(year)
        int(month)

        if not 1 <= int(month) <= 12:
            raise ValueError

    except (ValueError, AttributeError):
        selected_month = date.today().strftime("%Y-%m")

    # -----------------------------------------------------
    # SEARCH
    # -----------------------------------------------------

    search = request.args.get("Search", "").strip()

    # -----------------------------------------------------
    # CATEGORY FILTER
    # -----------------------------------------------------

    expense_category = request.args.get("Expense Category", "").strip()

    # -----------------------------------------------------
    # DATABASE CONNECTION
    # -----------------------------------------------------

    db = get_db()

    try:

        # =================================================
        # EXPENSE QUERY
        # =================================================

        query = """
            SELECT
                expense_id,
                expense_name,
                expense_amount,
                expense_category,
                expense_date
            FROM expense
            WHERE strftime('%Y-%m', expense_date) = ?
        """

        params = [selected_month]

        # Search filter
        if search:

            query += """
                AND expense_name LIKE ?
            """

            params.append(f"%{search}%")

        # Category filter
        if expense_category:

            query += """
                AND expense_category = ?
            """

            params.append(expense_category)

        query += """
            ORDER BY expense_date DESC,
                     expense_id DESC
        """

        expenses = db.execute(query, params).fetchall()

        # =================================================
        # TOTAL MONTHLY EXPENSE
        # =================================================

        result = db.execute(
            """
            SELECT
                COALESCE(
                    SUM(expense_amount),
                    0
                ) AS total_expense
            FROM expense
            WHERE strftime(
                '%Y-%m',
                expense_date
            ) = ?
            """,
            (selected_month,),
        ).fetchone()

        total_expense = float(result["total_expense"] or 0)

        # =================================================
        # SALARY
        # =================================================

        salary = get_salary(selected_month)

        # Make sure salary is numeric
        if salary is None:
            salary = 0.0
        else:
            salary = float(salary)

        # =================================================
        # SAVINGS
        # =================================================

        savings = salary - total_expense

        # =================================================
        # TARGET EXPENSE
        # =================================================

        target_expense = salary * 0.70

        if target_expense > 0:

            target_percentage = (total_expense / target_expense) * 100

        else:

            target_percentage = 0

        # =================================================
        # CATEGORY-WISE EXPENSE
        # =================================================

        category_data = db.execute(
            """
            SELECT
                expense_category,
                SUM(expense_amount) AS total
            FROM expense
            WHERE strftime(
                '%Y-%m',
                expense_date
            ) = ?
            GROUP BY expense_category
            ORDER BY total DESC
            """,
            (selected_month,),
        ).fetchall()

        # =================================================
        # DAILY EXPENSE
        # =================================================

        daily_data = db.execute(
            """
            SELECT
                expense_date,
                SUM(expense_amount) AS total
            FROM expense
            WHERE strftime(
                '%Y-%m',
                expense_date
            ) = ?
            GROUP BY expense_date
            ORDER BY expense_date
            """,
            (selected_month,),
        ).fetchall()

        # =================================================
        # WEEKLY EXPENSE
        # =================================================

        weekly_data = db.execute(
            """
            SELECT
                strftime(
                    '%Y-W%W',
                    expense_date
                ) AS week,
                SUM(expense_amount) AS total
            FROM expense
            WHERE strftime(
                '%Y-%m',
                expense_date
            ) = ?
            GROUP BY week
            ORDER BY week
            """,
            (selected_month,),
        ).fetchall()

        # =================================================
        # ESSENTIAL EXPENSE
        # =================================================

        essential_categories = (
            "Food",
            "Groceries",
            "Health",
            "Bills",
            "Rent",
            "Education",
        )

        placeholders = ",".join(["?"] * len(essential_categories))

        essential_data = db.execute(
            f"""
            SELECT
                expense_category,
                SUM(expense_amount) AS total
            FROM expense
            WHERE strftime(
                '%Y-%m',
                expense_date
            ) = ?

            AND expense_category IN (
                {placeholders}
            )

            GROUP BY expense_category
            ORDER BY total DESC
            """,
            (selected_month, *essential_categories),
        ).fetchall()

        # =================================================
        # DAYS IN MONTH
        # =================================================

        days_in_month = 30

        try:

            year = int(selected_month.split("-")[0])

            month = int(selected_month.split("-")[1])

            if month == 12:

                next_month = date(year + 1, 1, 1)

            else:

                next_month = date(year, month + 1, 1)

            current_month = date(year, month, 1)

            days_in_month = (next_month - current_month).days

        except Exception:

            days_in_month = 30

        # =================================================
        # DAILY AVERAGE
        # =================================================

        if days_in_month > 0:

            daily_average = total_expense / days_in_month

        else:

            daily_average = 0

    finally:

        db.close()

    # =====================================================
    # RENDER TEMPLATE
    # =====================================================

    return render_template(
        "index.html",
        expenses=expenses,
        categories=CATEGORIES,
        category_data=category_data,
        daily_data=daily_data,
        weekly_data=weekly_data,
        essential_data=essential_data,
        salary=salary,
        total_expense=total_expense,
        savings=savings,
        target_expense=target_expense,
        target_percentage=target_percentage,
        daily_average=daily_average,
        selected_month=selected_month,
        search=search,
        expense_category=expense_category,
    )


# =========================================================
# INSERT EXPENSE
# =========================================================


@app.post("/insert_expense")
def insert_expense():

    expense_name = request.form.get("Expense Name", "").strip()

    expense_amount = request.form.get("Expense Amount", "").strip()

    expense_category = request.form.get("Expense Category", "").strip()

    expense_date = request.form.get("Expense Date", "").strip()

    # -----------------------------------------------------
    # NAME VALIDATION
    # -----------------------------------------------------

    if not expense_name:

        return redirect("/")

    # -----------------------------------------------------
    # AMOUNT VALIDATION
    # -----------------------------------------------------

    try:

        expense_amount = float(expense_amount)

    except (ValueError, TypeError):

        return redirect("/")

    if expense_amount <= 0:

        return redirect("/")

    # -----------------------------------------------------
    # CATEGORY VALIDATION
    # -----------------------------------------------------

    if expense_category not in CATEGORIES:

        expense_category = "Misc"

    # -----------------------------------------------------
    # DATE VALIDATION
    # -----------------------------------------------------

    if not expense_date:

        expense_date = date.today().isoformat()

    # -----------------------------------------------------
    # INSERT
    # -----------------------------------------------------

    db = get_db()

    try:

        db.execute(
            """
            INSERT INTO expense (
                expense_name,
                expense_amount,
                expense_category,
                expense_date
            )
            VALUES (?, ?, ?, ?)
            """,
            (expense_name, expense_amount, expense_category, expense_date),
        )

        db.commit()

    finally:

        db.close()

    # Keep user on the month they added expense to
    month = expense_date[:7]

    return redirect(f"/?month={month}")


# =========================================================
# SAVE SALARY
# =========================================================


@app.post("/save_salary")
def save_salary_route():

    salary_amount = request.form.get("Salary Amount", "").strip()

    salary_month = request.form.get("Salary Month", "").strip()

    # -----------------------------------------------------
    # AMOUNT
    # -----------------------------------------------------

    try:

        salary_amount = float(salary_amount)

    except (ValueError, TypeError):

        return redirect("/")

    if salary_amount < 0:

        return redirect("/")

    # -----------------------------------------------------
    # MONTH
    # -----------------------------------------------------

    if not salary_month:

        salary_month = date.today().strftime("%Y-%m")

    # -----------------------------------------------------
    # SAVE
    # -----------------------------------------------------

    save_salary(salary_amount, salary_month)

    return redirect(f"/?month={salary_month}")


# =========================================================
# DELETE EXPENSE
# =========================================================


@app.post("/delete_expense/<int:expense_id>")
def delete_expense(expense_id):

    db = get_db()

    try:

        # Get date before deleting
        expense = db.execute(
            """
            SELECT expense_date
            FROM expense
            WHERE expense_id = ?
            """,
            (expense_id,),
        ).fetchone()

        if expense:

            month = expense["expense_date"][:7]

        else:

            month = date.today().strftime("%Y-%m")

        db.execute(
            """
            DELETE FROM expense
            WHERE expense_id = ?
            """,
            (expense_id,),
        )

        db.commit()

    finally:

        db.close()

    return redirect(f"/?month={month}")


# =========================================================
# LOCAL DEVELOPMENT
# =========================================================

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000, debug=True)
