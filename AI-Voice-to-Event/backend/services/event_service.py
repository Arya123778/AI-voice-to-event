from nlp.intent_classifier import classify
from nlp.event_extractor import extract_event
from processing.date_time_parser import parse_datetime, default_end
from validation.event_validator import validate_event

def build_event_draft(transcript: str) -> dict:
    """Runs the whole NLP pipeline on text. It does NOT save anything:
    the user must confirm the draft first (voice recognition is never 100% right)."""

    # Step 1: what does the user want to do?
    intent_result = classify(transcript)
    if intent_result["intent"] != "create_event":
        return {"transcript": transcript, **intent_result, "event": None, "errors": []}

    # Step 2: pull out title, people, place, and raw date/time phrases.
    extracted = extract_event(transcript)

    # Step 3: convert the phrases into real datetime objects.
    start = parse_datetime(extracted["date_text"], extracted["time_text"])
    end = default_end(start) if start else None

    event = {
        "title": extracted["title"],
        "start_time": start,
        "end_time": end,
        "location": extracted["location"],
        "attendees": extracted["attendees"],
    }

    # Step 4: check the draft for problems.
    errors = validate_event(event)

    return {"transcript": transcript, **intent_result, "event": event, "errors": errors}
