from sqlalchemy import Boolean, Column, Float, Integer, String
from app.database import Base


class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    category = Column(String, nullable=False)
    daily_rate = Column(Float, nullable=False)
    available = Column(Boolean, default=True)