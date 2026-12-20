from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, DateTime, Text
from database.connection import Base

# ---------- Database table (SQLAlchemy) ----------
class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    location = Column(String(200), nullable=True)
    attendees = Column(Text, nullable=True)          # stored as comma-separated string for simplicity
    created_at = Column(DateTime, default=datetime.utcnow)

# ---------- API schemas (Pydantic) ----------
# These define what JSON the frontend sends/receives, and validate types automatically.
class EventCreate(BaseModel):
    title: str
    start_time: datetime
    end_time: datetime
    location: Optional[str] = None
    attendees: List[str] = []

class EventOut(BaseModel):
    id: int
    title: str
    start_time: datetime
    end_time: datetime
    location: Optional[str]
    attendees: List[str]

    class Config:
        from_attributes = True   # lets Pydantic read directly from SQLAlchemy objects
