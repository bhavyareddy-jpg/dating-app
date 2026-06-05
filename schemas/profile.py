from pydantic import BaseModel

class EditProfile(BaseModel):
    name: str
    email: str
    phone: str
from pydantic import BaseModel
from typing import Optional

class EditProfile(BaseModel):
    name: str
    bio: str
    birth_day: str
    birth_month: str
    birth_year: str
    


class ProfileImageSelect(BaseModel):
    image_id: int