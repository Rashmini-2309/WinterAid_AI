from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from pathlib import Path
import sqlite3
from ml.demand_prediction import predict_demand
from ml.donation_matching import match_donation
from ml.urgency_model import classify_urgency

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB = Path("winteraid.db")

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS donations(
            id INTEGER PRIMARY KEY AUTOINCREMENT, donor TEXT, resource TEXT,
            quantity INTEGER, location TEXT, prepared_hours REAL DEFAULT 0,
            status TEXT DEFAULT 'Available')""")
        con.execute("""CREATE TABLE IF NOT EXISTS requests(
            id INTEGER PRIMARY KEY AUTOINCREMENT, shelter TEXT, resource TEXT,
            quantity INTEGER, beneficiaries INTEGER, location TEXT,
            urgency TEXT, status TEXT DEFAULT 'Open')""")

@app.route("/")
def home():
    with connect() as con:
        donations = con.execute("SELECT * FROM donations ORDER BY id DESC").fetchall()
        requests = con.execute("SELECT * FROM requests ORDER BY id DESC").fetchall()
    return render_template("index.html", donations=donations, requests=requests)

@app.post("/donate")
def donate():
    donor = request.form.get("donor", "").strip()
    resource = request.form.get("resource", "").strip()
    location = request.form.get("location", "").strip()
    try:
        quantity = int(request.form.get("quantity", "0"))
        hours = float(request.form.get("prepared_hours", "0"))
    except ValueError:
        flash("Enter valid numeric values.")
        return redirect(url_for("home"))
    if not donor or not resource or not location or quantity <= 0:
        flash("Complete all donation fields and use a quantity above zero.")
        return redirect(url_for("home"))
    with connect() as con:
        con.execute("INSERT INTO donations(donor,resource,quantity,location,prepared_hours) VALUES(?,?,?,?,?)",
                    (donor, resource, quantity, location, hours))
    flash("Donation added successfully.")
    return redirect(url_for("home"))

@app.post("/request")
def create_request():
    shelter = request.form.get("shelter", "").strip()
    resource = request.form.get("resource", "").strip()
    location = request.form.get("location", "").strip()
    try:
        quantity = int(request.form.get("quantity", "0"))
        beneficiaries = int(request.form.get("beneficiaries", "0"))
    except ValueError:
        flash("Enter valid numeric values.")
        return redirect(url_for("home"))
    if not shelter or not resource or not location or quantity <= 0 or beneficiaries <= 0:
        flash("Complete all request fields and use positive numbers.")
        return redirect(url_for("home"))
    urgency = classify_urgency(quantity, beneficiaries)
    with connect() as con:
        con.execute("""INSERT INTO requests(shelter,resource,quantity,beneficiaries,location,urgency)
                       VALUES(?,?,?,?,?,?)""",
                    (shelter, resource, quantity, beneficiaries, location, urgency))
    flash(f"Request added. Estimated priority: {urgency}.")
    return redirect(url_for("home"))

@app.route("/predict", methods=["GET", "POST"])
def predict():
    result = None
    if request.method == "POST":
        try:
            resource = request.form["resource"]
            beneficiaries = int(request.form["beneficiaries"])
            previous = int(request.form["previous_demand"])
            temperature = float(request.form["temperature"])
            result = predict_demand(resource, beneficiaries, previous, temperature)
        except (ValueError, KeyError):
            flash("Please enter valid prediction inputs.")
    return render_template("predict.html", result=result)

@app.route("/matches")
def matches():
    with connect() as con:
        donations = [dict(x) for x in con.execute("SELECT * FROM donations WHERE status='Available'").fetchall()]
        requests = [dict(x) for x in con.execute("SELECT * FROM requests WHERE status='Open'").fetchall()]
    pairs = []
    for d in donations:
        for r in requests:
            if d["resource"] == r["resource"]:
                pairs.append({"donation": d, "request": r,
                              "score": match_donation(d, r)})
    pairs.sort(key=lambda x: x["score"], reverse=True)
    return render_template("matches.html", pairs=pairs)

@app.route("/api/stats")
def stats():
    with connect() as con:
        d = con.execute("SELECT COUNT(*) FROM donations").fetchone()[0]
        r = con.execute("SELECT COUNT(*) FROM requests").fetchone()[0]
        total = con.execute("SELECT COALESCE(SUM(quantity),0) FROM donations").fetchone()[0]
    return jsonify({"donations": d, "requests": r, "quantity_donated": total})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
