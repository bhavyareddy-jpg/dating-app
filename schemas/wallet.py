from pydantic import BaseModel

class WalletCreate(BaseModel):
    balance: float

class WalletResponse(BaseModel):
    id: int
    balance: float

    class Config:
        orm_mode = True

class AddBalance(BaseModel):
    amount: float



class AddBalanceRequest(BaseModel):
    amount: float


class PaymentMethodRequest(BaseModel):
    amount: float
    payment_method: str


class UPIRequest(BaseModel):
    amount: float
    upi_provider: str


class CouponApplyRequest(BaseModel):
    coupon_code: str