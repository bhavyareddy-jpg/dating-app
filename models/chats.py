from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)   
    phone = Column(String(20), nullable=False)     
    message = Column(String(255))   
    time = Column(DateTime, default=datetime.utcnow)