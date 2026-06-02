from fastapi import APIRouter
from services import profile

router = APIRouter()

@router.get("/profile")
def get_profile():
    return {"message": "User Profile"}
from pydantic import BaseModel
from fastapi import APIRouter
from schemas.profile import EditProfile

router = APIRouter(prefix="/profile", tags=["Profile"])

@router.put("/edit")
def edit_profile(data: EditProfile):
    return {
        "message": "Profile updated successfully",
        "data": data
    }
