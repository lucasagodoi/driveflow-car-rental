from sqlalchemy.orm import Session
from app.models.car import Car


def create_car(db: Session, car_data):
    car = Car(**car_data.dict())
    db.add(car)
    db.commit()
    db.refresh(car)
    return car


def get_available_cars(db: Session):
    return db.query(Car).filter(Car.available == True).all()