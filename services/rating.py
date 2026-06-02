from sqlalchemy.orm import Session
from database import SessionLocal

def add_rating(db: Session, user_id: int, rating: float):
    new_rating = models.Rating(user_id=user_id, rating=rating)
    db.add(new_rating)
    db.commit()
    db.refresh(new_rating)
    return new_rating