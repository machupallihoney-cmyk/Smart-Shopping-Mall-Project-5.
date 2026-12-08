from datetime import datetime
from pathlib import Path
import sqlite3

from flask import Flask, flash, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "shopping_mall.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key-before-deployment"

CATEGORIES = ("Men's", "Women's", "Kids")
DISCOUNT_LIMIT = 10000.00
DISCOUNT_RATE = 15.00


def calculate_bill(amount: float) -> dict:
    """Calculate one category's discount and payable amount."""
    discount = amount * DISCOUNT_RATE / 100 if amount > DISCOUNT_LIMIT else 0.0
    return {
        "original": round(amount, 2),
        "discount": round(discount, 2),
        "payable": round(amount - discount, 2),
        "discount_rate": DISCOUNT_RATE if discount else 0.0,
    }


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS bills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                created_at TEXT NOT NULL,
                men_amount REAL NOT NULL,
                women_amount REAL NOT NULL,
                kids_amount REAL NOT NULL,
                original_total REAL NOT NULL,
                discount_total REAL NOT NULL,
                payable_total REAL NOT NULL
            )
        """)


def parse_amount(field_name: str, label: str) -> float:
    raw = request.form.get(field_name, "").strip()
    if not raw:
        raise ValueError(f"Please enter the {label} shopping amount.")
    try:
        amount = float(raw)
    except ValueError:
        raise ValueError(f"{label} amount must be a valid number.")
    if amount < 0:
        raise ValueError(f"{label} amount cannot be negative.")
    return round(amount, 2)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        customer_name = request.form.get("customer_name", "").strip()
        if not customer_name:
            flash("Please enter the customer name.", "error")
            return redirect(url_for("index"))

        try:
            amounts = {
                "Men's": parse_amount("men_amount", "Men's"),
                "Women's": parse_amount("women_amount", "Women's"),
                "Kids": parse_amount("kids_amount", "Kids"),
            }
        except ValueError as error:
            flash(str(error), "error")
            return redirect(url_for("index"))

        category_bills = {
            category: calculate_bill(amount)
            for category, amount in amounts.items()
        }
        original_total = round(sum(item["original"] for item in category_bills.values()), 2)
        discount_total = round(sum(item["discount"] for item in category_bills.values()), 2)
        payable_total = round(sum(item["payable"] for item in category_bills.values()), 2)
        created_at = datetime.now().strftime("%d %b %Y, %I:%M %p")

        with get_connection() as connection:
            cursor = connection.execute("""
                INSERT INTO bills (
                    customer_name, created_at, men_amount, women_amount, kids_amount,
                    original_total, discount_total, payable_total
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                customer_name, created_at, amounts["Men's"], amounts["Women's"],
                amounts["Kids"], original_total, discount_total, payable_total
            ))
            bill_id = cursor.lastrowid

        return render_template(
            "receipt.html",
            bill_id=bill_id,
            customer_name=customer_name,
            created_at=created_at,
            category_bills=category_bills,
            original_total=original_total,
            discount_total=discount_total,
            payable_total=payable_total,
        )

    return render_template("index.html", limit=DISCOUNT_LIMIT, rate=DISCOUNT_RATE)


@app.route("/history")
def history():
    with get_connection() as connection:
        bills = connection.execute(
            "SELECT * FROM bills ORDER BY id DESC LIMIT 100"
        ).fetchall()
    return render_template("history.html", bills=bills)


@app.route("/health")
def health():
    return {"status": "ok", "application": "Smart Shopping Mall Billing System"}


init_db()

if __name__ == "__main__":
    app.run(debug=True)
