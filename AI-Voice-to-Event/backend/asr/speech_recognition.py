from faster_whisper import WhisperModel
from config.settings import settings

# Load the model ONCE when the server starts (loading is slow, transcribing is fast).
# int8 + cpu = low memory use, works without a GPU. Use device="cuda" if you have one.
_model = WhisperModel(settings.WHISPER_MODEL, device="cpu", compute_type="int8")

def transcribe(audio_path: str) -> str:
    # Whisper detects the language automatically; set language="en" to force English.
    segments, info = _model.transcribe(audio_path, beam_size=5)

    # Whisper returns the text in small segments; join them into one sentence.
    text = " ".join(segment.text.strip() for segment in segments)
    return text.strip()
