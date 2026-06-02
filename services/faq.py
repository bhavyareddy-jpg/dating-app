from sqlalchemy.orm import Session
from database import SessionLocal


def get_faqs(db: Session):
    return db.query(models.FAQ).all()