from sqlalchemy import String, Integer, JSON, DateTime, func
from sqlalchemy.orm import mapped_column, Mapped
from app.database.base import Base
from datetime import datetime
class EventDB(Base):
    __tablename__ = 'events'
    id:Mapped[int] = mapped_column(primary_key=True, index=True)
    name:Mapped[str] = mapped_column(String(255), unique=True, index=True)
    payload :Mapped[dict] = mapped_column(JSON, nullable=False)
    producer: Mapped[str] = mapped_column(String(255), index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)