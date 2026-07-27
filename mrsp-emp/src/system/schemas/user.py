from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# Cliend payload
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    institution_id: Optional[str] = None
    college: str
    password: str
    role: str = "Participant"

# Sign-in payload — a body model, so credentials never ride in the URL
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# If client is requesting an update
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None   # only if they're changing it

# API response schema
class UserResponse(BaseModel):
    account_id: str
    full_name: str
    email: EmailStr
    institution_id: Optional[str] = None
    college: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True   # lets Pydantic read directly from an ORM object
