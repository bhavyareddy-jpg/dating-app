from sqlalchemy.orm import Session
from database import SessionLocal

def get_profile(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def update_profile(db: Session, user_id: int, data: dict):
    user = get_profile(db, user_id)
    for key, value in data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user