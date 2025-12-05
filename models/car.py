from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from models import Base

class Car(Base):
    __tablename__ = 'cars'
    
    id = Column(Integer, primary_key=True)
    make = Column(String)
    model = Column(String)
    year = Column(Integer)
    price = Column(Float)
    dealer_id = Column(Integer, ForeignKey('dealers.id'))
    
    dealer = relationship("Dealer", back_populates="cars")
    sales = relationship("Sale", back_populates="car")