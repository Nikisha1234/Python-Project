import sqlite3
import os

DB_DIR = os.path.join(os.path.dirname(__file__), "database")
DB_PATH = os.path.join(DB_DIR, "expense_tracker.db")


def get_connection():
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            payment_method TEXT DEFAULT 'Cash'
        )
    """)
    conn.commit()
    conn.close()


def insert_expense(amount, category, date, description, payment_method="Cash"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO expenses (amount, category, date, description, payment_method)
        VALUES (?, ?, ?, ?, ?)
    """, (amount, category, date, description, payment_method))
    conn.commit()
    conn.close()


def fetch_all_expenses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()


def fetch_expenses_by_category(category):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM expenses WHERE category = ? ORDER BY date DESC",
        (category,)
    )
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


def search_expenses(keyword):
    conn = get_connection()
    cursor = conn.cursor()
    like = f"%{keyword}%"
    cursor.execute("""
        SELECT * FROM expenses
        WHERE description LIKE ? OR category LIKE ?
        ORDER BY date DESC
    """, (like, like))
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


create_tables()