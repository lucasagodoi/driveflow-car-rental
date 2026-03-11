from datetime import date
from pydantic import BaseModel


class RentalCreate(BaseModel):
    user_id: int
    car_id: int
    start_date: date
    end_date: date


class RentalResponse(BaseModel):
    id: int
    user_id: int
    car_id: int
    start_date: date
    end_date: date
    total_price: float
    returned: bool

    class Config:
        from_attributes = True