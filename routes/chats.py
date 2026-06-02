from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.chats import Chat
from schemas.chats import ChatCreate, ChatResponse
from services import chats


router = APIRouter(prefix="/recent-chats", tags=["Recent Chats"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.post("/", response_model=ChatResponse)
def add_chat(chat: ChatCreate, db: Session = Depends(get_db)):
    new_chat = Chat(**chat.dict())
    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)
    return new_chat



@router.get("/", response_model=list[ChatResponse])
def get_chats(db: Session = Depends(get_db)):
    return db.query(Chat).order_by(Chat.time.desc()).all()