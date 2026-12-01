from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "coffee.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            votes INTEGER DEFAULT 0
        )
    """)

    count = conn.execute("SELECT COUNT(*) FROM coffees").fetchone()[0]

    if count == 0:
        coffees = [
            (1, "Cappuccino", "Rich espresso with steamed milk"),
            (2, "Latte", "Smooth coffee with creamy milk"),
            (3, "Espresso", "Strong and bold coffee"),
            (4, "Mocha", "Delicious chocolate coffee"),
            (5, "Americano", "Classic black coffee")
        ]

        conn.executemany(
            "INSERT INTO coffees (id, name, description) VALUES (?, ?, ?)",
            coffees
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/coffees")
def get_coffees():
    conn = get_db()
    coffees = conn.execute("SELECT * FROM coffees").fetchall()
    conn.close()

    return jsonify([dict(coffee) for coffee in coffees])


@app.route("/api/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    conn = get_db()

    cursor = conn.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Coffee not found"}), 404

    coffee = conn.execute(
        "SELECT * FROM coffees WHERE id = ?",
        (coffee_id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(coffee))


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)