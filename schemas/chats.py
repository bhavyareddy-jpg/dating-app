from pydantic import BaseModel
from datetime import datetime

class ChatCreate(BaseModel):
    name: str
    phone: str
    message: str

class ChatResponse(BaseModel):
    id: int
    name: str
    phone: str
    message: str
    time: datetime

    class Config:
        from_attributes = True