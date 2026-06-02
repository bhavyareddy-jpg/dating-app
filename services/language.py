from sqlalchemy.orm import Session
from database import SessionLocal

def get_languages(db: Session):
    return db.query(models.Language).all()


def set_language(db: Session, user_id: int, language: str):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    user.language = language
    db.commit()
    return user