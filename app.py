from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# CREATE DATABASE
def init_db():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            done INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


init_db()


# HOME PAGE
@app.route("/")
def home():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()

    return render_template("index.html", tasks=tasks)


# ADD TASK
@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")

    if task:
        conn = sqlite3.connect("tasks.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tasks (text, done) VALUES (?, ?)",
            (task, 0)
        )

        conn.commit()
        conn.close()

    return redirect("/")


# DELETE TASK
@app.route("/delete/<int:id>")
def delete_task(id):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")


# COMPLETE TASK
@app.route("/complete/<int:id>")
def complete_task(id):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET done = NOT done WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
 import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)