import os
import sqlite3

from flask import Flask, redirect, render_template, request, url_for


def create_app(db_path=None):
    app = Flask(__name__)
    path = db_path or os.environ.get("DB_PATH", "students.db")

    def query(sql, params=()):
        con = sqlite3.connect(path)
        try:
            with con:
                return con.execute(sql, params).fetchall()
        finally:
            con.close()

    query("CREATE TABLE IF NOT EXISTS students "
          "(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, course TEXT NOT NULL)")

    def form_values():
        return request.form["name"].strip(), request.form["course"].strip()

    @app.get("/")
    def index():
        return render_template("index.html", students=query("SELECT id, name, course FROM students"))

    @app.post("/add")
    def add():
        name, course = form_values()
        if name and course:
            query("INSERT INTO students (name, course) VALUES (?, ?)", (name, course))
        return redirect(url_for("index"))

    @app.post("/update/<int:sid>")
    def update(sid):
        name, course = form_values()
        if name and course:
            query("UPDATE students SET name=?, course=? WHERE id=?", (name, course, sid))
        return redirect(url_for("index"))

    @app.post("/delete/<int:sid>")
    def delete(sid):
        query("DELETE FROM students WHERE id=?", (sid,))
        return redirect(url_for("index"))

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
