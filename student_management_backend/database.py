from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from dotenv import load_dotenv
import os

load_dotenv()  # .env file load
DB_URL = os.getenv("DATABASE_URL")
engine = create_engine(DB_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
class Base(DeclarativeBase):
    pass
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()






#Even after creating the database, we still need SessionLocal to create a new database session per request, 
#so that each request works independently and safely with the database.
'''Database connect cheyadam
Session create cheyadam
Models ki Base ivvadam
FastAPI ki DB session ivvadam'''