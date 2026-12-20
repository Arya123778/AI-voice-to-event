from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Every field is read from the .env file automatically (same name, case-insensitive).
    DATABASE_URL: str = "sqlite:///./events.db"
    WHISPER_MODEL: str = "base"        # tiny / base / small / medium - bigger = more accurate but slower
    TIMEZONE: str = "Asia/Kolkata"     # used so "5pm" means 5pm in the user's timezone
    FRONTEND_URL: str = "http://localhost:5173"  # allowed origin for CORS

    class Config:
        env_file = "../.env"           # path is relative to where uvicorn is started (backend/)

# One shared settings object imported everywhere else.
settings = Settings()
