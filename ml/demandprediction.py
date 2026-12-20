
import joblib
import pandas as pd

# Load trained model
model = joblib.load("model/food_demand_model.pkl")

# Get number of people
people = int(input("Enter number of people needing food: "))

# Prepare input
data = pd.DataFrame({"people": [people]})

# Predict food demand
prediction = model.predict(data)

print("Number of people:", people)
print("Predicted food requirement:", round(prediction[0], 2), "kg")
