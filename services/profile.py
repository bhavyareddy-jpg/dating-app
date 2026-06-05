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
# services/profile.py

from sqlalchemy.orm import Session
from models.user import User


def get_profile(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def update_profile(db: Session, user_id: int, data):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        return None

    user.name = data.name
    user.bio = data.bio
    user.birth_day = data.birth_day
    user.birth_month = data.birth_month
    user.birth_year = data.birth_year

    db.commit()
    db.refresh(user)

    return user


def get_profile_images():
    return [
        {"id": 1},
        {"id": 2},
        {"id": 3},
        {"id": 4},
        {"id": 5},
        {"id": 6},
        {"id": 7},
        {"id": 8},
        {"id": 9},
        {"id": 10}
    ]


def select_profile_image(db: Session, user_id: int, image_id: int):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        return None

    user.profile_image_id = image_id

    db.commit()
    db.refresh(user)

    return user