from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.event import EventDB
from app.schemas.Event import EventCreate, EventResponse, EventUpdate
from app.events.dispatchers import dispatcher
router = APIRouter(prefix='/Event', tags=['Event'])

@router.post('/create_event', response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_Event(event:EventCreate, db:Session = Depends(get_db)):
    event_db = EventDB(
        name = event.name,
        payload = event.payload,
        producer = event.producer
    )
    
    db.add(event_db)
    db.commit()
    db.refresh(event_db)
    dispatcher.dispatch(event_db)

    return event_db

@router.get("/", response_model=list[EventResponse])
def event_list(db:Session = Depends(get_db)):
    event = db.query(EventDB).all()
    return event

@router.get('/{event_id}', response_model=EventResponse)
def get_event(event_id:int , db:Session = Depends(get_db)):
    event = db.query(EventDB).filter(EventDB.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    return event

@router.patch('/update/{event_id}',response_model=EventUpdate)
def update_event(event_id:int ,event_update = EventUpdate ,db:Session = Depends(get_db)):
    event = db.query(event_id).filter(EventDB.id == event_id).first()
    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    
    update_data = event_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(event, field, value)
    
    db.commit()
    db.refresh()
    return event