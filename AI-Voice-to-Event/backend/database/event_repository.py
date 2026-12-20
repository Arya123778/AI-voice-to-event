from sqlalchemy.orm import Session
from models.event_model import Event, EventCreate

# The repository is the ONLY place that talks to the database.
# Services call these functions and never write SQL themselves.

def create_event(db: Session, data: EventCreate) -> Event:
    event = Event(
        title=data.title,
        start_time=data.start_time,
        end_time=data.end_time,
        location=data.location,
        attendees=",".join(data.attendees),   # list -> "Rahul,Priya"
    )
    db.add(event)        # stage the new row
    db.commit()          # write it to disk
    db.refresh(event)    # reload so event.id is filled in
    return event

def get_all_events(db: Session):
    return db.query(Event).order_by(Event.start_time).all()

def delete_event(db: Session, event_id: int) -> bool:
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        return False
    db.delete(event)
    db.commit()
    return True
