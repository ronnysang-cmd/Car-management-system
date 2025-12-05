from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from models import Base

class Dealer(Base):
    __tablename__ = 'dealers'
    
    id = Column(Integer, primary_key=True)
    name = Column(String)
    location = Column(String)
    
    cars = relationship("Car", back_populates="dealer")