
import pandas as pd
import joblib

model = joblib.load("model/urgency_model.pkl")

people = int(input("Enter number of people: "))
days = int(input("Enter days waiting: "))
stock = int(input("Enter available food stock: "))

data = pd.DataFrame({
    "people": [people],
    "days_waiting": [days],
    "food_stock": [stock]
})

prediction = model.predict(data)

print("Predicted Urgency:", prediction[0])
