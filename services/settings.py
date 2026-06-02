from sqlalchemy.orm import Session
from database import SessionLocal

def get_settings(db: Session, user_id: int):
    return db.query(models.Settings).filter(models.Settings.user_id == user_id).first()


def update_settings(db: Session, user_id: int, data: dict):
    settings = get_settings(db, user_id)

    for key, value in data.items():
        setattr(settings, key, value)

    db.commit()
    db.refresh(settings)
    return settings