from pydantic import BaseModel

class CallCreate(BaseModel):
    name: str
    phone: str

class CallResponse(CallCreate):
    id: int

    class Config:
        orm_mode = True