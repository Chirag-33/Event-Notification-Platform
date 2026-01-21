from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)

class UserResponse(BaseModel):
    id:int
    email:EmailStr
    is_active: bool
    
    class Config:
        from_attributes = True
        
class UserLogin(BaseModel):
    email:EmailStr
    
        