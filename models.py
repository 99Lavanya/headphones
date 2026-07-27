from sqlalchemy import Column, Integer, String, Float
from database import Base

class Headphone(Base):
    __tablename__ = "headphones"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    type = Column(String(50), nullable=False)  