
import joblib
import pandas as pd

model = joblib.load("model/winter_demand_model.pkl")

people = int(input("Enter number of people needing winter essentials: "))

data = pd.DataFrame({"people": [people]})

prediction = model.predict(data)

print("Number of people:", people)
print("Predicted blankets required:", round(prediction[0]))
