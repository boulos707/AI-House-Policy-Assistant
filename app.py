from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from price_model import train_model, predict_price
from rag_engine import answer_policy

# -------------------------
# FastAPI app
# -------------------------
app = FastAPI()

# -------------------------
# CORS (required for React)
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # for development
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Load ML model once
# -------------------------
model, columns = train_model()

# -------------------------
# Request Schemas
# -------------------------
class HouseInput(BaseModel):
    house_age: float
    distance_to_city_center: float
    rooms: int
    bathrooms: int
    area_sqm: float


class PolicyQuestion(BaseModel):
    question: str

# -------------------------
# Endpoints
# -------------------------
@app.post("/predict")
def predict_house_price(data: HouseInput):
    price = predict_price(model, columns, data.dict())
    return {"predicted_price": round(price, 2)}


@app.post("/policy")
def policy_question(q: PolicyQuestion):
    answer = answer_policy(q.question)
    return {"answer": answer}
