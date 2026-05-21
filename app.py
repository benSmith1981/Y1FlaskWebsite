from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

app = Flask(__name__)
app.secret_key = "SECRET123"  # Change in production


# ---------- DB Helpers ----------
def get_db():
    db = app.config.get("DATABASE", "database.db")
    conn = sqlite3.connect(db, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,       -- we'll store email here
        password TEXT NOT NULL,              -- hashed password
        must_change_password INTEGER NOT NULL DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()

# Home page
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/caloriecounter", methods=['GET', 'POST'])
def caloriecounter():
    if request.method == 'POST':
        # Access form data using the 'name' attribute from HTML
        miles_ran = request.form.get('milesran')
        bench_presses = request.form.get('benchpresses')
        calories = (float(miles_ran) * 100) + (float(bench_presses) * 5)
        # Logic to save to DB or send an email goes here
        print(f"New message from {miles_ran}: {bench_presses}")

        return render_template("caloriecounter.html", calories=calories    )

    return render_template("caloriecounter.html")

# Contact page
@app.route("/contact", methods=['GET', 'POST'])
def contact():

    if request.method == 'POST':
        # Access form data using the 'name' attribute from HTML
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # Logic to save to DB or send an email goes here
        print(f"New message from {name}: {message}")

        return render_template("contact.html", message="Thank you for your message!"    )

    
    return render_template("contact.html")

# Projects page
@app.route("/myprojects")
def projects():
    projects = ["Snapfeast - recipe generating app","Personal Portfolio Website"]
    return render_template("projects.html", 
                           projs=projects,
                           sunny=False)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)