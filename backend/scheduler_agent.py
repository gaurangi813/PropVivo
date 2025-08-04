from backend import database, llm_agent
import re
from collections import defaultdict
from datetime import datetime

def extract_availability(message):
    match = re.search(r"(\d{1,2}(am|pm))", message.lower())
    if match:
        return match.group(1)
    return None

def schedule_from_chat():
    db = database.SessionLocal()
    messages = db.query(database.Chat).all()

    user_availability = defaultdict(list)
    unclear_responses = []

    for msg in messages:
        time = extract_availability(msg.message)
        if time:
            user_availability[time].append(msg.email)
        else:
            followup = llm_agent.ask_followup(msg.message)
            unclear_responses.append({"user": msg.name, "question": followup})

    common_time = max(user_availability, key=lambda t: len(user_availability[t]), default=None)

    if common_time:
        meeting = database.Meeting(
            title="Team Sync",
            date=str(datetime.now().date()),
            time=common_time,
            participants=",".join(user_availability[common_time])
        )
        db.add(meeting)
        db.commit()
        db.refresh(meeting)

        return {
            "success": True,
            "meeting": meeting.__dict__,
            "unclear_responses": unclear_responses
        }

    return {
        "success": False,
        "message": "Could not find common time",
        "unclear_responses": unclear_responses
    }