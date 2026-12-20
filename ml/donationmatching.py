
import pandas as pd

# Available donations
donations = pd.DataFrame({
    "donation_id": [1, 2, 3, 4],
    "item": ["Food", "Blankets", "Jackets", "Food"],
    "quantity": [200, 100, 50, 150],
    "location": ["Hyderabad", "Hyderabad", "Secunderabad", "Hyderabad"]
})

# Requests from shelters
requests = pd.DataFrame({
    "request_id": [101, 102, 103, 104],
    "item": ["Food", "Blankets", "Jackets", "Food"],
    "quantity": [150, 60, 30, 100],
    "location": ["Hyderabad", "Hyderabad", "Secunderabad", "Hyderabad"],
    "urgency": ["High", "High", "Medium", "Low"]
})

# Prioritize urgent requests
priority = {"High": 1, "Medium": 2, "Low": 3}
requests["priority"] = requests["urgency"].map(priority)
requests = requests.sort_values("priority")

print("SMART DONATION MATCHING RESULTS")
print("--------------------------------")

# Match donations with requests
for index, request in requests.iterrows():

    for i, donation in donations.iterrows():

        if (donation["item"] == request["item"] and
            donation["location"] == request["location"] and
            donations.at[i, "quantity"] > 0):

            matched = min(
                donations.at[i, "quantity"],
                request["quantity"]
            )

            print("Request ID:", request["request_id"])
            print("Donation ID:", donation["donation_id"])
            print("Item:", request["item"])
            print("Matched Quantity:", matched)
            print("Urgency:", request["urgency"])
            print("----------------------------")

            donations.at[i, "quantity"] -= matched
            request["quantity"] -= matched

            if request["quantity"] == 0:
                break

    if request["quantity"] > 0:
        print("Unfulfilled quantity for request",
              request["request_id"], ":", request["quantity"])
