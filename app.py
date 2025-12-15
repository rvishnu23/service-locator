from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("database.db")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/services")
def services():
    category = request.args.get("category", "").strip()
    area = request.args.get("area", "").strip()

    db = get_db()
    cursor = db.cursor()

    if category or area:
        query = "SELECT * FROM services WHERE 1=1"
        params = []

        if category:
            query += " AND category = ?"
            params.append(category)

        if area:
            query += " AND area = ?"
            params.append(area)

        cursor.execute(query, params)
    else:
        # IMPORTANT: show all services if no filter
        cursor.execute("SELECT * FROM services")

    services = cursor.fetchall()
    db.close()

    return render_template("services.html", services=services)


@app.route("/add_service", methods=["GET", "POST"])
def add_service():
    if request.method == "POST":
        data = request.form
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO services 
            (service_name, category, area, phone, description)
            VALUES (?, ?, ?, ?, ?)
        """, (
            data["service_name"],
            data["category"],
            data["area"],
            data["phone"],
            data["description"]
        ))
        db.commit()
        db.close()
        return redirect("/services")

    return render_template("add_service.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0",port="10000")
