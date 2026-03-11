from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.rental_schema import RentalCreate, RentalResponse
from app.services.rental_service import create_rental, return_car

router = APIRouter(prefix="/rentals", tags=["Rentals"])


@router.post("/", response_model=RentalResponse)
def rent_car(rental: RentalCreate, db: Session = Depends(get_db)):
    try:
        return create_rental(db, rental)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.patch("/{rental_id}/return", response_model=RentalResponse)
def finish_rental(rental_id: int, db: Session = Depends(get_db)):
    try:
        return return_car(db, rental_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))