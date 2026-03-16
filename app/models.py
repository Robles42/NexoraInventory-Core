from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String) # Nexora o IconicHats
    name = Column(String)
    stock = Column(Integer)
    price = Column(Float)