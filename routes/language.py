from fastapi import APIRouter
from schemas.language import LanguageUpdate

router = APIRouter(prefix="/language", tags=["Language"])

@router.put("/")
def change_language(data: LanguageUpdate):
    return {
        "message": "Language changed",
        "language": data.language
    }