from datetime import datetime, timedelta
import dateparser
from config.settings import settings

DEFAULT_DURATION = timedelta(hours=1)   # if the user never says how long, assume 1 hour

def parse_datetime(date_text, time_text):
    if not date_text and not time_text:
        return None

    # Combine the pieces: "next friday" + "5 pm" -> "next friday 5 pm"
    combined = f"{date_text or ''} {time_text or ''}".strip()

    return dateparser.parse(
        combined,
        settings={
            "PREFER_DATES_FROM": "future",        # "Friday" means the upcoming Friday, not the past one
            "TIMEZONE": settings.TIMEZONE,
            "RETURN_AS_TIMEZONE_AWARE": False,    # keep naive datetimes to match our DB column
            "RELATIVE_BASE": datetime.now(),      # reference point for "tomorrow", "in 2 hours", etc.
        },
    )

def default_end(start: datetime) -> datetime:
    return start + DEFAULT_DURATION
