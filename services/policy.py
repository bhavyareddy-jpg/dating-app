from sqlalchemy.orm import Session
from database import SessionLocal

def get_policies(db: Session):
    return db.query(models.Policy).all()