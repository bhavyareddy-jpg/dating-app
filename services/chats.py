from sqlalchemy.orm import Session
from database import SessionLocal
from models.chats import Chat

def send_message(db: Session, sender_id: int, receiver_id: int, message: str):
    chat = models.Chat(sender_id=sender_id, receiver_id=receiver_id, message=message)
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return chat


def get_chats(db: Session, user_id: int):
    return db.query(models.Chat).filter(
        (models.Chat.sender_id == user_id) |
        (models.Chat.receiver_id == user_id)
    ).all()