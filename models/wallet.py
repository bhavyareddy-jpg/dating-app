from sqlalchemy import Column, Integer, Float,String

from database import Base

class Wallet(Base):
    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True, index=True)
    balance = Column(Float, default=0.0)
    
class Wallet(Base):
    __tablename__ = "wallet"

    id = Column(Integer, primary_key=True,index=True)
    user_id = Column(Integer)
    balance = Column(Float,default=0)


class WalletTransaction(Base):
    __tablename__ = "wallet_transactions"

    id = Column(Integer,primary_key=True,index=True)

    user_id = Column(Integer)

    recharge_amount = Column(Float)

    tax_amount = Column(Float)

    total_amount = Column(Float)

    coupon_code = Column(String(100),nullable=True)

    payment_method = Column(String(50))

    upi_provider = Column(String(50),nullable=True)

    payment_id = Column(String(100))

    status = Column(String(20))