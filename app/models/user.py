# the purpose is for creating database for users using orm tool

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    encrypted_bio = Column(String, nullable=True)  
    created_at = Column(DateTime(timezone=True), server_default=func.now())


