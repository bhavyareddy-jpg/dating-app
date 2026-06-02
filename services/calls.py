from sqlalchemy.orm import Session
from database import Base, SessionLocal
from models.calls import Call

def create_call(db: Session, caller_id: int, receiver_id: int):
    call = models.Call(caller_id=caller_id, receiver_id=receiver_id)
    db.add(call)
    db.commit()
    db.refresh(call)
    return call


def get_calls(db: Session, user_id: int):
    return db.query(models.Call).filter(
        (models.Call.caller_id == user_id) |
        (models.Call.receiver_id == user_id)
    ).all()