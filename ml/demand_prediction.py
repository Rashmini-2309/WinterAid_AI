# Demonstration model: trained on generated sample data.
# Replace this with verified historical NGO demand data before making real-world claims.
import numpy as np
from sklearn.ensemble import RandomForestRegressor

_RESOURCES = {"Food": 0, "Blankets": 1, "Warm Clothing": 2}
_model = None

def _train_demo_model():
    rng = np.random.default_rng(42)
    n = 1200
    resource = rng.integers(0, 3, n)
    beneficiaries = rng.integers(20, 501, n)
    previous = rng.integers(10, 401, n)
    temperature = rng.uniform(4, 30, n)
    # Illustrative relationship only; not learned from real NGO records.
    cold_factor = np.maximum(0, 20 - temperature)
    y = (0.55 * beneficiaries + 0.35 * previous
         + (resource == 1) * cold_factor * 2.5
         + (resource == 2) * cold_factor * 1.8
         + rng.normal(0, 12, n))
    X = np.column_stack([resource, beneficiaries, previous, temperature])
    model = RandomForestRegressor(n_estimators=120, random_state=42)
    model.fit(X, np.maximum(y, 0))
    return model

def predict_demand(resource, beneficiaries, previous_demand, temperature):
    global _model
    if resource not in _RESOURCES:
        raise ValueError("Unknown resource category")
    if min(beneficiaries, previous_demand) < 0:
        raise ValueError("Inputs cannot be negative")
    if _model is None:
        _model = _train_demo_model()
    X = [[_RESOURCES[resource], beneficiaries, previous_demand, temperature]]
    quantity = max(0, int(round(float(_model.predict(X)[0]))))
    level = "High" if quantity >= 200 else "Medium" if quantity >= 90 else "Low"
    return {"resource": resource, "predicted_quantity": quantity, "demand_level": level,
            "notice": "Demo estimate from synthetic training data; validate with real records."}
