from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.contact import ContactCreate, ContactResponse
from models.contact import Contact
from services import contact

router = APIRouter(prefix="/contact", tags=["Contact"])

@router.post("/", response_model=ContactResponse)
def create_contact(contact: ContactCreate, db: Session = Depends(get_db)):
    new_contact = Contact(**contact.dict())
    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)
    return new_contact

@router.post("/")
def send_message(contact: ContactCreate, db: Session = Depends(get_db)):
    msg = Contact(**contact.dict())
    db.add(msg)
    db.commit()
    return msg