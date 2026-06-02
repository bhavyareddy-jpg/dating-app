from fastapi import APIRouter
from services import settings

router = APIRouter()

@router.get("/settings")
def get_settings():
    return {"message": "Settings Page"}