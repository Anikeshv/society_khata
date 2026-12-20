from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, Field

app = FastAPI(title="Society Khata API")

# Temporary Database

customers = [
    {
        "customer_id": 1234,
        "name": "Sharma Ji",
        "flat": "A302"
    },
    {
        "customer_id": 5678,
        "name": "Verma Ji",
        "flat": "A303"
    }
]

udhars = [
    {
        "customer_id": 1234,
        "amount": 120,
        "description": "Milk + Bread"
    },
    {
        "customer_id": 5678,
        "amount": 160,
        "description": "Milk + Fruits"
    }
]

# Home Route

@app.get("/")
def index():

    return {
        "message": "Welcome to Society Khata API"
    }

















