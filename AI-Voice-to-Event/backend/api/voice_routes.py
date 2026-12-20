import os
import shutil
import tempfile
from fastapi import APIRouter, UploadFile, File, HTTPException
from asr.speech_recognition import transcribe
from services.event_service import build_event_draft

router = APIRouter(prefix="/voice", tags=["voice"])

@router.post("/process")
async def process_voice(audio: UploadFile = File(...)):
    # Whisper needs a file on disk, so write the upload to a temp file first.
    suffix = os.path.splitext(audio.filename or "")[1] or ".webm"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(audio.file, tmp)
        tmp_path = tmp.name

    try:
        transcript = transcribe(tmp_path)               # audio -> text
        if not transcript:
            raise HTTPException(400, "No speech detected.")
        return build_event_draft(transcript)            # text -> structured draft
    finally:
        os.remove(tmp_path)                             # always clean up the temp file
