from sqlalchemy import create_engine, Column, String, DateTime, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./chat.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Chat(Base):
    __tablename__ = "chat"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    message = Column(String)
    timestamp = Column(DateTime)

class Meeting(Base):
    __tablename__ = "meeting"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    date = Column(String)
    time = Column(String)
    participants = Column(String)

Base.metadata.create_all(bind=engine)