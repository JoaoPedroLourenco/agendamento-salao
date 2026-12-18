from sqlalchemy import create_engine
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker,DeclarativeBase
import os

load_dotenv()

DATABASE = os.getenv("DATABASE_CONNECTION")

engine = create_engine(DATABASE)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()