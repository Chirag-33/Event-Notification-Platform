from sqlalchemy import String, Integer,Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class UserDB(Base):
    __tablename__ = 'users'
    
    id:Mapped[int] = mapped_column(primary_key=True, index=True)
    email:Mapped[str] = mapped_column(String(255),unique=True,index=True)
    hashed_password:Mapped[str] = mapped_column(String(255))
    is_active : Mapped[bool] = mapped_column(Boolean, default=True)