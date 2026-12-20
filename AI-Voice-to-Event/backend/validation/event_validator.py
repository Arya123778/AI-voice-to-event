from datetime import datetime

def validate_event(event: dict) -> list:
    """Returns a list of problems. An empty list means the event is valid."""
    errors = []

    if not event.get("title") or event["title"] == "Untitled event":
        errors.append("Could not understand the event title.")

    start, end = event.get("start_time"), event.get("end_time")

    if start is None:
        errors.append("Could not understand the date/time.")
    else:
        if start < datetime.now():
            errors.append("The event time is in the past.")
        if end and end <= start:
            errors.append("End time must be after start time.")

    # The frontend shows these messages to the user so they can fix the draft manually.
    return errors
