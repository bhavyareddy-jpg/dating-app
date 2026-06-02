from pydantic import BaseModel

class EditProfile(BaseModel):
    name: str
    email: str
    phone: str