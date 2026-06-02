from sqlalchemy import Column, Integer, String
from database import Base

class Call(Base):
    __tablename__ = "calls"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)   
    phone = Column(String(20), nullable=False)  