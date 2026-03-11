# DriveFlow - Car Rental Management API

DriveFlow is a backend application designed to simulate a real-world car rental system.  
The API allows user registration, vehicle management, rental creation, vehicle return processing, and automatic price calculation based on the rental duration.

The project was built using a modular architecture with FastAPI and SQLAlchemy, following good backend development practices.

---

## Features

- User registration
- Vehicle registration
- List available cars
- Create rentals
- Return rented vehicles
- Automatic rental price calculation
- Vehicle availability control
- RESTful API structure
- Interactive API documentation using Swagger

---

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Pytest

---

## Project Structure

driveflow-car-rental/

app/  
&nbsp;&nbsp;main.py  
&nbsp;&nbsp;database.py  

models/  
&nbsp;&nbsp;user.py  
&nbsp;&nbsp;car.py  
&nbsp;&nbsp;rental.py  

schemas/  
&nbsp;&nbsp;user_schema.py  
&nbsp;&nbsp;car_schema.py  
&nbsp;&nbsp;rental_schema.py  

routes/  
&nbsp;&nbsp;users.py  
&nbsp;&nbsp;cars.py  
&nbsp;&nbsp;rentals.py  

services/  
&nbsp;&nbsp;user_service.py  
&nbsp;&nbsp;car_service.py  
&nbsp;&nbsp;rental_service.py  

utils/  

tests/  

seed_data.py  
requirements.txt  
README.md  

---

## Installation

Clone the repository

git clone https://github.com/lucasagodoi/driveflow-car-rental.git  
cd driveflow-car-rental  

Create a virtual environment

python -m venv venv

Activate the virtual environment on Windows

venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

Run the API

uvicorn app.main:app --reload

---

## API Documentation

After running the server, open the interactive API documentation in your browser:

http://127.0.0.1:8000/docs

This interface allows you to test all endpoints directly.

---

## Example Workflow

1. Create a user using **POST /users/**
2. Register a car using **POST /cars/**
3. List available cars using **GET /cars/**
4. Create a rental using **POST /rentals/**
5. Return the rented car using **PATCH /rentals/{rental_id}/return**

---

## Business Rules

- A car cannot be rented if it is unavailable
- Rental end date must be after the start date
- Returning a car updates its availability
- Total rental value is calculated based on the number of rental days and the car daily rate

---

## Future Improvements

- JWT authentication
- Admin roles
- Password hashing
- PostgreSQL integration
- Docker support
- Automated tests
- Frontend dashboard

---

## About the Project

This project was developed as part of my backend development portfolio to demonstrate knowledge in API development, database modeling, and implementation of business rules using Python and FastAPI.

---

## Author

Lucas Abreu Godoi  
Software Engineering Student  
Based in Espírito Santo, Brazil  

Languages  
Portuguese  
English  
Spanish  

GitHub  
https://github.com/lucasagodoi

---

## License

MIT License

## API Preview

![Swagger Preview](./assets/swagger.png)