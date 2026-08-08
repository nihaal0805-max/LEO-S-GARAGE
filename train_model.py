import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import joblib

# Load dataset
data = pd.read_csv("bike_dataset.csv")

# Label encoders
type_encoder = LabelEncoder()
experience_encoder = LabelEncoder()
usage_encoder = LabelEncoder()
bike_encoder = LabelEncoder()

# Encode categorical columns
data["Type"] = type_encoder.fit_transform(data["Type"])
data["Experience"] = experience_encoder.fit_transform(data["Experience"])
data["Usage"] = usage_encoder.fit_transform(data["Usage"])
data["Bike"] = bike_encoder.fit_transform(data["Bike"])

# Features and target
X = data[["Budget", "Type", "Experience", "Usage"]]
y = data["Bike"]

# Train Decision Tree model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Save model and encoders
joblib.dump(model, "bike_model.pkl")
joblib.dump(type_encoder, "type_encoder.pkl")
joblib.dump(experience_encoder, "experience_encoder.pkl")
joblib.dump(usage_encoder, "usage_encoder.pkl")
joblib.dump(bike_encoder, "bike_encoder.pkl")

print("✅ AI Model Trained Successfully!")