from fastapi import APIRouter
from services import transactions

router = APIRouter()

@router.get("/transactions")
def get_transactions():
    return {"message": "Transactions List"}