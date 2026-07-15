import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

st.set_page_config(
    page_title="Custom AI Chatbot",
    page_icon="🤖"
)

# Load environment variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

st.write("API Key Loaded:", api_key is not None)

if not api_key:
    st.error("Google API Key not found.")
    st.stop()

# Create client
client = genai.Client(api_key=api_key)

# UI
st.title("🤖 Custom AI Chatbot")
st.write("Powered by Google Gemini 2.5 Flash")

# Clear Chat
if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()

# Initialize history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Show previous messages
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:

    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    prompt = ""

    for msg in st.session_state.chat_history:
        prompt += f"{msg['role']}: {msg['content']}\n"

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            )
        answer = response.text
        except Exception as e:
        st.error(f"Error: {e}")
        st.stop()

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })