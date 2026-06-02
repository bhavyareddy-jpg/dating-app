from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.calls import Call
from pydantic import BaseModel
from pydantic import BaseModel
from schemas.calls import CallCreate, CallResponse
from services import calls 


router = APIRouter(prefix="/recent-calls", tags=["Calls"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def add_call(call: CallCreate, db: Session = Depends(get_db)):
    new_call = Call(**call.dict())
    db.add(new_call)
    db.commit()
    db.refresh(new_call)
    return new_call

@router.get("/")
def get_calls(db: Session = Depends(get_db)):
    return db.query(Call).all()