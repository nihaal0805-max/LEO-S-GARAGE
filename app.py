from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import json
import joblib

app = Flask(__name__)
app.secret_key = "leosgarage_secret_key"
pending_request={}

# ----------------------------
# Load Bike Database
# ----------------------------
with open("bikes.json", "r") as file:
    bikes = json.load(file)

# ----------------------------
# Load AI Model
# ----------------------------
model = joblib.load("bike_model.pkl")
type_encoder = joblib.load("type_encoder.pkl")
experience_encoder = joblib.load("experience_encoder.pkl")
usage_encoder = joblib.load("usage_encoder.pkl")
bike_encoder = joblib.load("bike_encoder.pkl")


# ----------------------------
# SQLite Connection
# ----------------------------
def get_db():
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    return conn


# ----------------------------
# LOGIN
# ----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()

        user = conn.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()

        conn.close()

        if user:
            session["user"] = user["fullname"]
            return redirect(url_for("home"))

        return render_template(
            "login.html",
            error="Invalid Username or Password"
        )

    return render_template("login.html")


# ----------------------------
# REGISTER
# ----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        print("Reached register route")

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        print(fullname, email)

        if password != confirm_password:
            print("Passwords don't match")
            return render_template(
                "register.html",
                error="Passwords do not match."
            )

        conn = get_db()

        existing = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        print("Existing user:", existing)

        if existing:
            conn.close()
            return render_template(
                "register.html",
                error="Email already exists."
            )

        conn.execute(
            "INSERT INTO users(fullname,email,password) VALUES(?,?,?)",
            (fullname, email, password)
        )

        conn.commit()
        conn.close()

        print("User inserted successfully")

        return redirect(url_for("login"))

    return render_template("register.html")
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# ----------------------------
# HOME (Protected)
# ----------------------------
@app.route("/")
def home():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template(
        "index.html",
        username=session["user"]
    )


# ----------------------------
# AI Recommendation
# ----------------------------
# ----------------------------
# AI Recommendation (Loading)
# ----------------------------
@app.route("/recommend", methods=["POST"])
def recommend():

    if "user" not in session:
        return redirect(url_for("login"))

    global pending_request

    pending_request = {
        "budget": request.form["budget"],
        "bike_type": request.form["bike_type"],
        "experience": request.form["experience"],
        "usage": request.form["usage"]
    }

    return render_template("loading.html")

# ----------------------------
# Recommendation Result
# ----------------------------
@app.route("/recommend_result")
def recommend_result():

    if "user" not in session:
        return redirect(url_for("login"))

    global pending_request

    try:

        budget = int(pending_request["budget"])
        bike_type = pending_request["bike_type"]
        experience = pending_request["experience"]
        usage = pending_request["usage"]

        user = [[
            budget,
            type_encoder.transform([bike_type])[0],
            experience_encoder.transform([experience])[0],
            usage_encoder.transform([usage])[0]
        ]]

        prediction = model.predict(user)[0]

        predicted_bike = bike_encoder.inverse_transform([prediction])[0]

        recommendations = []

        for bike in bikes:

            if bike["price"] > budget:
                continue

            score = 0

            if bike["name"] == predicted_bike:
                score += 50

            if bike["type"] == bike_type:
                score += 20

            if bike["experience"] == experience:
                score += 15

            if bike["usage"] == usage:
                score += 10

            difference = budget - bike["price"]

            if difference <= 20000:
                score += 10
            elif difference <= 50000:
                score += 8
            elif difference <= 100000:
                score += 5
            else:
                score += 2

            bike_copy = bike.copy()
            bike_copy["score"] = score

            if score >= 90:
                bike_copy["match"] = 99
            elif score >= 75:
                bike_copy["match"] = 96
            elif score >= 60:
                bike_copy["match"] = 93
            elif score >= 45:
                bike_copy["match"] = 90
            else:
                bike_copy["match"] = 85

            recommendations.append(bike_copy)

        recommendations.sort(
            key=lambda x: (x["score"], x["price"]),
            reverse=True
        )

        recommendations = recommendations[:3]

        pending_request = {}

        if len(recommendations) == 0:
            return render_template(
                "result.html",
                bikes=[],
                username=session["user"],
                error="No bikes found within your budget."
            )

        return render_template(
            "result.html",
            bikes=recommendations,
            username=session["user"]
        )

    except Exception as e:

        return render_template(
            "result.html",
            bikes=[],
            username=session["user"],
            error=str(e)
        )

# ----------------------------
# Run App
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)