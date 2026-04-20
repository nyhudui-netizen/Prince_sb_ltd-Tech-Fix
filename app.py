from flask import Flask, render_template, request
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(__file__), "info.db")

def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)
    return connection


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/signup", methods=["POST", "GET"])
def signup():
    if request.method == "POST":
        py_email = request.form["iemail"]
        py_name = request.form["iname"]
        py_password = request.form["ipassword"]

        hashed_password = generate_password_hash(py_password)

        connection = get_db()
        cur = connection.cursor()

        cur.execute("SELECT * FROM details WHERE email=?", (py_email,))
        existing = cur.fetchone()

        if existing:
            connection.close()
            return render_template("signup.html", error="An account with this email already exists.")

        cur.execute(
            "INSERT INTO details(email, name, password) VALUES(?,?,?)",
            (py_email, py_name, hashed_password)
        )
        connection.commit()
        connection.close()
        return render_template("index.html")

    return render_template("signup.html")


@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        py_email = request.form["iemail"]
        py_password = request.form["ipassword"]

        connection = get_db()
        cur = connection.cursor()

        cur.execute("SELECT * FROM details WHERE email=?", (py_email,))
        row = cur.fetchone()
        connection.close()

        if row and check_password_hash(row[3], py_password):
            return render_template("index.html")
        else:
            return render_template("login.html", error="Wrong email or password.")

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=False)
