from pydantic import BaseModel, Field
from typing import Dict, Optional, Any
from datetime import datetime

class EventCreate(BaseModel):
    name:str = Field(..., max_length=50)
    payload : Dict[str,Any]
    producer : str = Field(..., max_length=100)

class EventResponse(BaseModel):
    id: int
    name: str
    payload : Dict[str,Any]
    producer: str
    created_at : datetime
    
    class Config:
        from_attributes = True
        
class EventUpdate(BaseModel):
    name:Optional [str] = Field(None, max_length=255)
    payload:Optional[Dict[str,Any]] = None
    