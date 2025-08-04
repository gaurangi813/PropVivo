from fastapi import FastAPI, HTTPException
from backend import crud, scheduler_agent, database, emailer
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from backend.models import ChatInput

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def root():
    return {"message": "PropVivo AI/ML Intern API"}

@app.post("/post_message")
def post_message(data: crud.ChatInput):
    return crud.save_message(data)

@app.get("/get_chat", response_model=List[crud.ChatInput])
def get_chat():
    return crud.fetch_chat()

@app.post("/schedule_meeting")
def schedule_meeting():
    result = scheduler_agent.schedule_from_chat()
    if result['success']:
        emailer.send_confirmation_emails(result['meeting'])
    return result