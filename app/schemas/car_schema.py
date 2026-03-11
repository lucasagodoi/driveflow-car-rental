from pydantic import BaseModel


class CarCreate(BaseModel):
    brand: str
    model: str
    year: int
    category: str
    daily_rate: float


class CarResponse(BaseModel):
    id: int
    brand: str
    model: str
    year: int
    category: str
    daily_rate: float
    available: bool

    class Config:
        from_attributes = True