from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas import BookingCreate
from app import crud

router = APIRouter(prefix="/bookings", tags=["Bookings"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=dict)
def book_service(data: BookingCreate, db: Session = Depends(get_db)):
    booking = crud.create_booking(db, data)
    return {
        "message": "Booking Created Successfully",
        "id": booking.id,  
        "name": "Pankaj",
        "phone": "9999999999",
        "service": "Cleaning",
        "description": "Test from Swagger"
    }
