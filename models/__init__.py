from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = 'sqlite:///data/database.db'

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autoflush=True, bind=engine)

class Base(DeclarativeBase): pass