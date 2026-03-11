from fastapi import FastAPI
from app.database import Base, engine
from app.routes import users, cars, rentals
from app.models import user, car, rental

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DriveFlow API",
    description="A complete car rental management system built with FastAPI.",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(cars.router)
app.include_router(rentals.router)


@app.get("/")
def root():
    return {"message": "DriveFlow API is running successfully"}