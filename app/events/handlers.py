from app.models.event import EventDB

def log_event(event:EventDB):
    print(
        f"[Event] {event.name}| producer = {event.producer} | payload={event.payload}"

    )
    