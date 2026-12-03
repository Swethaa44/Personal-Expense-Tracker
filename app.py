
from flask import Flask, render_template, request, redirect, Response
import sqlite3
import csv
import io
from datetime import date

app = Flask(__name__)


# Connect to database
def get_db_connection():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Validate expense details
def validate_expense(name, amount, category, expense_date):

    allowed_categories = [
        "Food", "Travel", "Shopping", "Education", "Others"
    ]

    if not name.strip():
        return "Expense name cannot be empty."

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return "Please enter a valid amount."

    if amount <= 0:
        return "Amount must be greater than zero."

    if category not in allowed_categories:
        return "Please select a valid category."

    if not expense_date:
        return "Please select a date."

    return None


# Home page
@app.route("/")
def home():

    search = request.args.get("search", "").strip()
    selected_category = request.args.get("category", "")

    conn = get_db_connection()

    query = "SELECT * FROM expenses WHERE 1=1"
    parameters = []

    if search:
        query += " AND name LIKE ?"
        parameters.append("%" + search + "%")

    if selected_category:
        query += " AND category = ?"
        parameters.append(selected_category)

    query += " ORDER BY date DESC"

    expenses = conn.execute(query, parameters).fetchall()

    total_expenses = conn.execute(
        "SELECT SUM(amount) FROM expenses"
    ).fetchone()[0] or 0

    current_month = date.today().strftime("%Y-%m")

    monthly_expenses = conn.execute(
        "SELECT SUM(amount) FROM expenses WHERE date LIKE ?",
        (current_month + "%",)
    ).fetchone()[0] or 0

    total_transactions = conn.execute(
        "SELECT COUNT(*) FROM expenses"
    ).fetchone()[0]

    category_totals = conn.execute("""
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
    """).fetchall()

    monthly_report = conn.execute("""
        SELECT
            strftime('%Y-%m', date) AS month,
            SUM(amount) AS total
        FROM expenses
        GROUP BY strftime('%Y-%m', date)
        ORDER BY month DESC
    """).fetchall()

    conn.close()

    return render_template(
        "index.html",
        expenses=expenses,
        total_expenses=total_expenses,
        monthly_expenses=monthly_expenses,
        total_transactions=total_transactions,
        category_totals=category_totals,
        monthly_report=monthly_report,
        search=search,
        selected_category=selected_category
    )


# Add expense
@app.route("/add", methods=["POST"])
def add_expense():

    name = request.form.get("name", "")
    amount = request.form.get("amount", "")
    category = request.form.get("category", "")
    expense_date = request.form.get("date", "")

    error = validate_expense(name, amount, category, expense_date)

    if error:
        return error, 400

    conn = get_db_connection()

    conn.execute(
        """INSERT INTO expenses
           (name, amount, category, date)
           VALUES (?, ?, ?, ?)""",
        (name.strip(), float(amount), category, expense_date)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Delete expense
@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Edit expense
@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense(expense_id):

    conn = get_db_connection()

    if request.method == "POST":

        name = request.form.get("name", "")
        amount = request.form.get("amount", "")
        category = request.form.get("category", "")
        expense_date = request.form.get("date", "")

        error = validate_expense(name, amount, category, expense_date)

        if error:
            conn.close()
            return error, 400

        conn.execute(
            """UPDATE expenses
               SET name = ?, amount = ?, category = ?, date = ?
               WHERE id = ?""",
            (name.strip(), float(amount), category, expense_date, expense_id)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    expense = conn.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    ).fetchone()

    conn.close()

    if expense is None:
        return "Expense not found", 404

    return render_template("edit.html", expense=expense)


# Export expenses to CSV
@app.route("/export")
def export_expenses():

    conn = get_db_connection()

    expenses = conn.execute(
        "SELECT * FROM expenses ORDER BY date DESC"
    ).fetchall()

    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID", "Expense Name", "Amount",
        "Category", "Date"
    ])

    for expense in expenses:
        writer.writerow([
            expense["id"],
            expense["name"],
            expense["amount"],
            expense["category"],
            expense["date"]
        ])

    csv_data = "\ufeff" + output.getvalue()
    output.close()

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=expenses_report.csv"
        }
    )


# Run application
if __name__ == "__main__":
    create_table()
    app.run(debug=True)
