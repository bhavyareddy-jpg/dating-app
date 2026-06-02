from fastapi import APIRouter
from schemas.rating import RatingCreate
from services import rating 

router = APIRouter(prefix="/rate-us", tags=["Rate Us"])

@router.post("/")
def rate_us(data: RatingCreate):
    return {
        "message": "Thank you for rating",
        "rating": data.rating,
        "feedback": data.feedback
    }