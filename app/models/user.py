from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class User(Base):
    tablename = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    password = Column(String)
    role = Column(String, default="user")
    is_verified = Column(Boolean, default=False)