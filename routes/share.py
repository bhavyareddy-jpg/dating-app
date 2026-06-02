from fastapi import APIRouter
from services import share 

router = APIRouter(prefix="/share-app", tags=["Share App"])

@router.get("/")
def share_app():
    return {
        "share_link": "https://yourapp.com/download"
    }