from fastapi import APIRouter
from schemas.language import LanguageUpdate
from services import language 

router = APIRouter(prefix="/language", tags=["Language"])

@router.put("/")
def change_language(data: LanguageUpdate):
    return {
        "message": "Language changed",
        "language": data.language
    }