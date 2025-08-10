import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

_engine = None
SessionLocal = None

def init():
    global _engine, SessionLocal
    user = os.getenv("DB_USER","vitalion")
    pwd = os.getenv("DB_PASSWORD","vitalion")
    host = os.getenv("DB_HOST","localhost")
    port = os.getenv("DB_PORT","5432")
    name = os.getenv("DB_NAME","vitalion")
    url = f"postgresql://{user}:{pwd}@{host}:{port}/{name}"
    _engine = create_engine(url, pool_pre_ping=True, pool_size=5, max_overflow=10)
    SessionLocal = sessionmaker(bind=_engine)
    # ensure schema is present (optional: run schema.sql manually)
