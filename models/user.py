from sqlalchemy import Column,Integer,String
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(100))
    email = Column(String(100),unique=True)
    phone = Column(String(20))
    password = Column(String(255))
from sqlalchemy import Column, Integer, String

profile_image = Column(String)