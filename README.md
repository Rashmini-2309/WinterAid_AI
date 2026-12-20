<<<<<<< HEAD
# WinterAid AI
AI-assisted food and winter essentials donation coordination demo.

## Features
- Register food, blanket and warm-clothing donations.
- Register shelter requests and estimate request priority.
- Demonstration demand prediction using a Random Forest trained on synthetic sample data.
- Heuristic donation matching by resource, quantity and location similarity.

## Run locally
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Important model limitations
The demand model is trained on synthetic demonstration data. Its predictions are not validated against real NGO demand records and must not be used to make real distribution or safety decisions. The urgency baseline and donation matching score are rule-based heuristics, not trained ML models.

## Planned extensions
- Train and evaluate models using verified historical NGO data.
- Add authenticated user roles.
- Integrate AWS S3, DynamoDB, Lambda and Amazon Bedrock with appropriate credentials and permissions.
- Add delivery status tracking and safe food-handling validation.
=======
# WinterAid_AI
AI-powered food and winter essentials donation management platform
>>>>>>> origin/main
