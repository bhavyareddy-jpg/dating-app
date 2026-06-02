from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.wallet import Wallet
from schemas.wallet import AddBalanceRequest
from services import wallet 

router = APIRouter(prefix="/wallet", tags=["Wallet"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_wallet(db: Session = Depends(get_db)):
    wallet = Wallet(balance=0)
    db.add(wallet)
    db.commit()
    db.refresh(wallet)
    return wallet

@router.get("/")
def get_wallet(db: Session = Depends(get_db)):
    return db.query(Wallet).all()
from fastapi import APIRouter
import uuid

router = APIRouter(
    prefix="/wallet",
    tags=["Wallet"]
)
@router.get("/balance")
def get_balance():

    return {
        "balance":0
    }
@router.get("/packages")
def packages():

    return [
        {"amount":25,"bonus":"0%"},
        {"amount":50,"bonus":"6%"},
        {"amount":100,"bonus":"15%"},
        {"amount":140,"bonus":"20%"},
        {"amount":200,"bonus":"25%"},
        {"amount":300,"bonus":"35%"},
        {"amount":500,"bonus":"35%"},
        {"amount":900,"bonus":"35%"},
        {"amount":1900,"bonus":"40%"},
        {"amount":2200,"bonus":"45%"},
        {"amount":3500,"bonus":"60%"}
    ]

@router.get("/cashback/{amount}")
def cashback(amount: int):

    packages = {
        25: 0,
        50: 6,
        100: 15,
        140: 20,
        200: 25,
        300: 35,
        500: 35,
        900: 35,
        1900: 40,
        2200: 45,
        3500: 60
    }

    bonus_percentage = packages.get(amount, 0)

    cashback_amount = round(amount * bonus_percentage / 100, 2)

    return {
        "amount": amount,
        "bonus_percentage": f"{bonus_percentage}%",
        "cashback": cashback_amount,
        "message": f"Get ₹{cashback_amount} Extra cashback on this pack"
    }

@router.post("/add-balance")
def add_balance(data: dict):
    print("Received:", data)

    amount = data.get("amount")

    if amount is None:
        return {"error": "amount is required"}

    tax = round(float(amount) * 0.2822, 2)
    total = round(float(amount) + tax, 2)

    return {
        "recharge_amount": amount,
        "taxes": tax,
        "total_amount": total
    }
@router.get("/coupons")
def coupons():

    return [
        {
            "coupon":"WELCOME10",
            "discount":"10%"
        },
        {
            "coupon":"FIRST20",
            "discount":"20%"
        }
    ]
    

@router.post("/apply-coupon")
def apply_coupon(data: dict):

    coupon = data.get("coupon")

    if coupon == "WELCOME10":
        return {
            "message": "Coupon Applied",
            "discount": "10%"
        }

    elif coupon == "FIRST20":
        return {
            "message": "Coupon Applied",
            "discount": "20%"
        }

    return {
        "message": "Invalid Coupon"
    }
@router.get("/payment-methods")
def payment_methods():

    return [
        "UPI",
        "Credit/Debit Card",
        "QR Scan & Pay"
    ]
@router.get("/upi-providers")
def upi_providers():

    return [
        "Google Pay",
        "PhonePe",
        "Other UPI"
    ]
@router.post("/pay")
def pay(data:dict):

    payment_id = str(uuid.uuid4())

    return {
        "status":"success",
        "payment_id":payment_id
    }
@router.get("/payment-success/{payment_id}")
def payment_success(payment_id:str):

    return {
        "title":"Welcome to Premium",
        "message":"Your premium membership is now active.",
        "payment_id":payment_id,
        "status":"success"
    }
@router.get("/explore-matches")
def explore_matches():

    return {
        "message":"Navigate to Matches Screen"
    }
@router.get("/go-home")
def go_home():

    return {
        "message":"Navigate to Home Screen"
    }