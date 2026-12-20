
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib
import os

# Sample dataset
data = {
    "people": [10, 20, 50, 100, 150, 200, 30, 60, 120, 250],
    "days_waiting": [1, 2, 1, 2, 1, 3, 5, 6, 7, 8],
    "food_stock": [20, 15, 10, 5, 0, 0, 15, 5, 0, 0],
    "urgency": [
        "Low", "Low", "Medium", "High", "High",
        "High", "Medium", "High", "High", "High"
    ]
}

df = pd.DataFrame(data)

# Input and output
X = df[["people", "days_waiting", "food_stock"]]
y = df["urgency"]

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/urgency_model.pkl")

print("Urgency Classification Model Trained Successfully!")
