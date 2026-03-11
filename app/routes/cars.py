from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.car_schema import CarCreate, CarResponse
from app.services.car_service import create_car, get_available_cars

router = APIRouter(prefix="/cars", tags=["Cars"])


@router.post("/", response_model=CarResponse)
def register_car(car: CarCreate, db: Session = Depends(get_db)):
    return create_car(db, car)


@router.get("/", response_model=list[CarResponse])
def list_available_cars(db: Session = Depends(get_db)):
    return get_available_cars(db)