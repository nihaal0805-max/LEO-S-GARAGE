from flask import Flask, render_template, request
import json
import joblib

app = Flask(__name__)

# Load bike database
with open("bikes.json", "r") as file:
    bikes = json.load(file)

# Load AI model
model = joblib.load("bike_model.pkl")
type_encoder = joblib.load("type_encoder.pkl")
experience_encoder = joblib.load("experience_encoder.pkl")
usage_encoder = joblib.load("usage_encoder.pkl")
bike_encoder = joblib.load("bike_encoder.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/recommend", methods=["POST"])
def recommend():
    try:

        budget = int(request.form["budget"])
        bike_type = request.form["bike_type"]
        experience = request.form["experience"]
        usage = request.form["usage"]

        # Encode user input
        user = [[
            budget,
            type_encoder.transform([bike_type])[0],
            experience_encoder.transform([experience])[0],
            usage_encoder.transform([usage])[0]
        ]]

        # AI Prediction
        prediction = model.predict(user)[0]
        predicted_bike = bike_encoder.inverse_transform([prediction])[0]

        print("AI Predicted:", predicted_bike)

        recommendations = []

        for bike in bikes:

            # Never recommend bikes above budget
            if bike["price"] > budget:
                continue

            score = 0

            # AI predicted bike gets highest score
            if bike["name"] == predicted_bike:
                score += 50

            if bike["type"] == bike_type:
                score += 20

            if bike["experience"] == experience:
                score += 15

            if bike["usage"] == usage:
                score += 10

            # Prefer bikes closer to the user's budget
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

            # Match percentage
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

        # Highest score first
        recommendations.sort(
            key=lambda x: (x["score"], x["price"]),
            reverse=True
        )

        # Only Top 3 bikes
        recommendations = recommendations[:3]

        if len(recommendations) == 0:
            return render_template(
                "result.html",
                bikes=[],
                error="No bikes found within your budget."
            )

        return render_template(
            "result.html",
            bikes=recommendations
        )

    except Exception as e:

        return render_template(
            "result.html",
            bikes=[],
            error=str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)