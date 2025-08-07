from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.base import Base 

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}) # pt multithreading
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# deschide sesiunea de bd
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    from app.models import db_model 
    Base.metadata.create_all(bind=engine)
