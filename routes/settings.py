from fastapi import APIRouter

router = APIRouter()

@router.get("/settings")
def get_settings():
    return {"message": "Settings Page"}