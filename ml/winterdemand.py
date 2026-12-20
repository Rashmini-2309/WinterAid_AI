
import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

# Sample winter essentials dataset
data = {
    "people": [50, 100, 150, 200, 250, 300, 350, 400, 450, 500],
    "blankets": [50, 100, 150, 200, 250, 300, 350, 400, 450, 500]
}

df = pd.DataFrame(data)

# Input and output
X = df[["people"]]
y = df["blankets"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/winter_demand_model.pkl")

print("Winter Essentials Model Trained Successfully!")
