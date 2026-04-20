from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, replace with specific origins like ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message": "API running"}

@app.post("/predict")
def predict(budget:int, interaction:int, time_spent:int):
    features = np.array([[budget, interaction, time_spent]])
    score = model.predict_proba(features)[0][1] * 100

    category = "Cold"
    if score > 80:
        category = "Hot"
    elif score > 40:
        category = "Warm"

    return {"score": round(score,2), "category": category}
