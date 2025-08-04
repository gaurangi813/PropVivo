from pydantic import BaseModel
from datetime import datetime
from typing import List

class ChatInput(BaseModel):
    name: str
    email: str
    message: str
    timestamp: datetime = None

    class Config:
        orm_mode = True

class MeetingDetails(BaseModel):
    title: str
    date: str
    time: str
    participants: List[str]