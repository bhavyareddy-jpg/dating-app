from fastapi import APIRouter
from services import account 

router = APIRouter(tags=["Account"])


@router.post("/logout")
def logout():
    return {"message": "User logged out"}
@router.delete("/delete")
def delete_account(): 
    return {"message": "Account deleted "}