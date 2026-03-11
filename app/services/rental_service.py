from sqlalchemy.orm import Session
from app.models.car import Car
from app.models.rental import Rental
from app.models.user import User


def create_rental(db: Session, rental_data):
    car = db.query(Car).filter(Car.id == rental_data.car_id).first()
    user = db.query(User).filter(User.id == rental_data.user_id).first()

    if not car:
        raise ValueError("Car not found")

    if not user:
        raise ValueError("User not found")

    if not car.available:
        raise ValueError("Car is not available")

    rental_days = (rental_data.end_date - rental_data.start_date).days
    if rental_days <= 0:
        raise ValueError("End date must be after start date")

    total_price = rental_days * car.daily_rate

    rental = Rental(
        user_id=rental_data.user_id,
        car_id=rental_data.car_id,
        start_date=rental_data.start_date,
        end_date=rental_data.end_date,
        total_price=total_price,
        returned=False
    )

    car.available = False

    db.add(rental)
    db.commit()
    db.refresh(rental)
    return rental


def return_car(db: Session, rental_id: int):
    rental = db.query(Rental).filter(Rental.id == rental_id).first()

    if not rental:
        raise ValueError("Rental not found")

    car = db.query(Car).filter(Car.id == rental.car_id).first()

    rental.returned = True
    car.available = True

    db.commit()
    db.refresh(rental)
    return rental