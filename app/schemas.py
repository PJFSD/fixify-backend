from pydantic import BaseModel

class BookingCreate(BaseModel):
    name: str
    phone: str
    service: str
    description: str
