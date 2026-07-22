from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: int
    days_in_actual_month: int
    spec: str


@app.post("/")
def calculate_proration(req: ProrationRequest):
    difference = req.new_price - req.old_price

    if req.spec == "v1":
        divisor = 30
    elif req.spec == "v2":
        divisor = req.days_in_actual_month
        if divisor <= 0:
            raise HTTPException(status_code=400, detail="Invalid days_in_actual_month")
    else:
        raise HTTPException(status_code=400, detail="Invalid spec")

    charge = difference * (req.days_remaining / divisor)

    return {
        "charge": round(charge, 2)
    }
