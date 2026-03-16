# the purpose of these is to create Control request & response data
from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserUpdateBio(BaseModel):
    bio: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    bio: Optional[str] = None

    class Config:
        from_attributes = True
           
              

