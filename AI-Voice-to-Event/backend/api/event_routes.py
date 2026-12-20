from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from database import event_repository as repo
from models.event_model import EventCreate, EventOut

router = APIRouter(prefix="/events", tags=["events"])

def _to_out(event) -> EventOut:
    # DB stores attendees as "A,B" - convert back to a list for the API response.
    return EventOut(
        id=event.id, title=event.title, start_time=event.start_time,
        end_time=event.end_time, location=event.location,
        attendees=event.attendees.split(",") if event.attendees else [],
    )

@router.post("", response_model=EventOut)
def save_event(data: EventCreate, db: Session = Depends(get_db)):
    # Called AFTER the user confirms the draft on the frontend.
    return _to_out(repo.create_event(db, data))

@router.get("", response_model=list[EventOut])
def list_events(db: Session = Depends(get_db)):
    return [_to_out(e) for e in repo.get_all_events(db)]

@router.delete("/{event_id}")
def remove_event(event_id: int, db: Session = Depends(get_db)):
    if not repo.delete_event(db, event_id):
        raise HTTPException(404, "Event not found")
    return {"deleted": True}
