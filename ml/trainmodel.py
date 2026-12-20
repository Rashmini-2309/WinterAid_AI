
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import os

# Sample food demand dataset
data = {
    "people": [50, 100, 150, 200, 250, 300, 350, 400, 450, 500],
    "food_kg": [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
}

df = pd.DataFrame(data)

# Input and output
X = df[["people"]]
y = df["food_kg"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5

print("Food Demand Model Trained Successfully")
print("MAE:", mae)
print("RMSE:", rmse)

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/food_demand_model.pkl")

print("Model saved successfully!")
