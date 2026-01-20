from fastapi import FastAPI
from app.database import engine, Base
from app.routes import booking
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(booking.router)

@app.get("/")
def root():
    return {"message": "Fixify Backend Running"}
