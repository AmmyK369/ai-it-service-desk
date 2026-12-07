from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL="sqlite:///./service_desk.db"

engine= create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal =sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base= declarative_base()

# create databse dependency

def get_db():
    db=SessionLocal()
    try:
        yield db  #provides that session to our API endpoint.
    finally:
        db.close()