from fastapi import APIRouter

router = APIRouter(tags=["Policy"])


@router.get("/terms")
def terms():
    return {"message": "Terms and Conditions here"}


@router.get("/privacy")
def privacy():
    return {"message": "Privacy Policy here"}