import streamlit as st
import requests
import datetime

# Replace with your actual deployed backend URL
BACKEND_URL = "http://0.0.0.0:10000"

st.title("🧠 PropVivo Group Chat Scheduler")

# --- User Input Section ---
name = st.text_input("Name")
email = st.text_input("Email")
message = st.text_area("Message")

# --- Send Message Section ---
if st.button("Send Message"):
    if name and email and message:
        try:
            res = requests.post(f"{BACKEND_URL}/post_message", json={
                "name": name,
                "email": email,
                "message": message,
                "timestamp": str(datetime.datetime.now())
            })
            if res.status_code == 200:
                st.success("✅ Message sent successfully!")
            else:
                st.error(f"❌ Failed to send message: {res.status_code}")
        except Exception as e:
            st.error(f"⚠️ Error sending message: {e}")
    else:
        st.warning("Please fill all the fields.")

# --- Chat History Section ---
st.markdown("---")
st.header("📜 Chat History")

try:
    response = requests.get(f"{BACKEND_URL}/get_chat")
    response.raise_for_status()
    chat = response.json()

    if not chat:
        st.info("No messages yet.")
    else:
        for msg in chat:
            st.write(f"[{msg['timestamp']}] **{msg['name']}**: {msg['message']}")
except requests.exceptions.RequestException as e:
    st.error(f"❌ Failed to fetch chat: {e}")
except requests.exceptions.JSONDecodeError:
    st.error("⚠️ Backend returned an invalid or empty JSON response.")
    st.text(f"Raw response: {response.text}")

# --- Meeting Scheduler ---
if st.button("🕒 Schedule Meeting"):
    try:
        result = requests.post(f"{BACKEND_URL}/schedule_meeting").json()

        if result.get("success"):
            st.success(f"📅 Meeting Scheduled at {result['meeting']['time']}")
        else:
            st.warning(result.get("message", "Scheduling failed."))

        if result.get("unclear_responses"):
            st.subheader("🔁 Follow-up Questions Needed")
            for item in result["unclear_responses"]:
                st.info(f"{item['user']}: {item['question']}")
    except requests.exceptions.RequestException as e:
        st.error(f"❌ Error scheduling meeting: {e}")
    except requests.exceptions.JSONDecodeError:
        st.error("⚠️ Backend returned an invalid or empty JSON response for meeting scheduling.")
