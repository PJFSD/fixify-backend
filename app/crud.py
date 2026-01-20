from sqlalchemy.orm import Session
from .models import Booking

def create_booking(db: Session, data):
    booking = Booking(**data.dict())
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking
