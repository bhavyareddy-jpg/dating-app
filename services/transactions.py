from sqlalchemy.orm import Session
from database import SessionLocal

def create_transaction(db: Session, user_id: int, amount: float):
    txn = models.Transaction(user_id=user_id, amount=amount)
    db.add(txn)
    db.commit()
    db.refresh(txn)
    return txn


def get_transactions(db: Session, user_id: int):
    return db.query(models.Transaction).filter(models.Transaction.user_id == user_id).all()