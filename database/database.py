from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATA_DIR = Path("datos")
DATA_DIR.mkdir(exist_ok=True)

DB_URL = f"sqlite:///{(DATA_DIR / 'cafeteria.db').as_posix()}"
engine = create_engine(DB_URL, echo=True, future=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


