from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings
from database.connection import Base, engine
from api import voice_routes, event_routes

# Create tables on startup if they do not exist yet.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Voice-to-Event")

# CORS lets the React dev server (different port) call this API from the browser.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(voice_routes.router)
app.include_router(event_routes.router)

# Run with:  uvicorn main:app --reload
