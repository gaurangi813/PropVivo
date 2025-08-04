from backend import database
from backend.models import ChatInput
from sqlalchemy.orm import Session
from datetime import datetime

def save_message(data: ChatInput):
    db = database.SessionLocal()
    if not data.timestamp:
        data.timestamp = datetime.now()
    msg = database.Chat(
        name=data.name,
        email=data.email,
        message=data.message,
        timestamp=data.timestamp
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return {"status": "Message saved"}

def fetch_chat():
    db = database.SessionLocal()
    return db.query(database.Chat).all()