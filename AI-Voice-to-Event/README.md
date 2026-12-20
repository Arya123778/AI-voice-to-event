# AI Voice-to-Event

Speak an event ("Schedule a team meeting with Rahul next Friday at 5 pm") and it becomes a calendar event.

Pipeline: Audio -> Whisper -> Intent -> spaCy -> dateparser -> Validator -> (user confirms) -> DB

## Run

```bash
# Backend
cd backend
pip install -r requirements.txt
python -m spacy download en_core_web_sm
cd ../ml && python model_evaluation.py   # trains intent model (needs datasets/intents.csv with columns: text,label)
cd ../backend && uvicorn main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```
