from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config.settings import settings

# SQLite needs check_same_thread=False because FastAPI uses multiple threads.
connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(settings.DATABASE_URL, connect_args=connect_args)

# Each request gets its own session (a short-lived DB conversation).
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# All ORM models inherit from this Base so SQLAlchemy can create their tables.
Base = declarative_base()

def get_db():
    # FastAPI dependency: opens a session for a request and always closes it afterwards.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
