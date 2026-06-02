from sqlalchemy.orm import Session
from database import SessionLocal
from models.contact import Contact

def create_contact(db: Session, name: str, email: str, message: str):
    contact = models.Contact(name=name, email=email, message=message)
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact