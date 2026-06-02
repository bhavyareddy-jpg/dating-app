from fastapi import APIRouter
from services import faq

router = APIRouter(prefix="/faqs", tags=["FAQs"])


@router.get("/")
def get_faqs():
    return [
        {
            "question": "What is this app?",
            "answer": "This is a demo application."
        },
        {
            "question": "How to use wallet?",
            "answer": "Go to wallet section and add money."
        },
        {
            "question": "How to contact support?",
            "answer": "Use Contact Us form."
        }
    ]