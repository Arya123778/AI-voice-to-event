import re
import spacy

# spaCy's small English model includes a Named Entity Recognizer (NER).
nlp = spacy.load("en_core_web_sm")

# Command words at the start of a sentence that are not part of the event title.
FILLER_PREFIX = re.compile(
    r"^(please\s+)?(can you\s+)?(schedule|set up|setup|book|create|add|remind me (to|about)|arrange)\s+(a|an|the)?\s*",
    re.IGNORECASE,
)

def extract_event(text: str) -> dict:
    doc = nlp(text)
    date_parts, time_parts, locations, attendees = [], [], [], []

    # Walk through every entity spaCy found and sort it into a bucket.
    for ent in doc.ents:
        if ent.label_ == "DATE":
            date_parts.append(ent.text)               # "next Friday", "tomorrow"
        elif ent.label_ == "TIME":
            time_parts.append(ent.text)               # "5 pm", "evening"
        elif ent.label_ in ("GPE", "LOC", "FAC"):
            locations.append(ent.text)                # "Pune", "conference room"
        elif ent.label_ == "PERSON":
            attendees.append(ent.text)                # "Rahul"

    # Build the title: remove date/time/person text from the sentence so only the "what" remains.
    title = text
    for chunk in date_parts + time_parts:
        title = title.replace(chunk, "")
    title = FILLER_PREFIX.sub("", title)
    # Remove leftover connector words like "on", "at", "for" at the end ("Team sync on at" -> "Team sync").
    title = re.sub(r"\b(on|at|for|in|by)\b\s*$", "", title.strip(), flags=re.IGNORECASE)
    title = re.sub(r"\s+", " ", title).strip(" ,.")

    return {
        "title": title.capitalize() or "Untitled event",
        "date_text": " ".join(date_parts) or None,
        "time_text": " ".join(time_parts) or None,
        "location": locations[0] if locations else None,
        "attendees": attendees,
    }
