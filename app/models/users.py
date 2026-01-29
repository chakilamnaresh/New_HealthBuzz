import enum
from sqlalchemy import Column,String,Boolean,Enum

from app.core.database import BASE

class UserRole(str, enum.Enum):
    patient = "patient"
    doctor = "doctor"
    pharmacy = "pharmacy"
    insurance = "insurance"
    admin = "admin"

class User(BASE):
    __tablename__ = "users"

    id = Column(String,primary_key=True) 