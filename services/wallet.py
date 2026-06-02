from sqlalchemy.orm import Session
from database import Base
from models.wallet import Wallet

def get_wallet(db: Session, user_id: int):
    return db.query(models.Wallet).filter(models.Wallet.user_id == user_id).first()


def add_balance(db: Session, user_id: int, amount: float):
    wallet = get_wallet(db, user_id)

    if not wallet:
        wallet = models.Wallet(user_id=user_id, balance=0)
        db.add(wallet)

    wallet.balance += amount
    db.commit()
    db.refresh(wallet)
    return wallet