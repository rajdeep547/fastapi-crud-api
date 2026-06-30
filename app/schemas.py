from pydantic import BaseModel, EmailStr, Field, validator
from datetime import datetime
from typing import Optional

# Schema for creating a user
class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, description="User's full name")
    email: EmailStr = Field(..., description="Valid email address")
    age: int = Field(..., ge=0, le=150, description="Age between 0 and 150")
    
    @validator('name')
    def validate_name(cls, v):
        if not v.strip():
            raise ValueError('Name cannot be empty')
        return v.strip()

# Schema for updating a user (all fields optional)
class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=0, le=150)

# Schema for response (includes ID and timestamps)
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

# Schema for delete response
class DeleteResponse(BaseModel):
    message: str
    deleted_user: UserResponse