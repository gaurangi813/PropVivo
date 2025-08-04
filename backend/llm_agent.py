import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def ask_followup(message: str) -> str:
    prompt = f'''
You are a helpful assistant helping to schedule a meeting. 
A user wrote: "{message}"
If their availability is unclear, generate a polite follow-up question asking for a specific time or day.

Respond only with the follow-up question.
'''
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=50
        )
        return response['choices'][0]['message']['content'].strip()
    except Exception as e:
        print("LLM error:", e)
        return "Could you please specify a time you’re available?"