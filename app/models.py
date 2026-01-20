from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from .database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    phone = Column(String(20))
    service = Column(String(100))
    description = Column(Text)
