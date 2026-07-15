import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Page Config
st.set_page_config(
    page_title="Custom AI Chatbot",
    page_icon="🤖"
)

# Load Environment Variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Google API Key not found.")
    st.stop()

# Gemini Client
client = genai.Client(api_key=api_key)

# UI
st.title("🤖 Custom AI Chatbot")
st.write("Powered by Google Gemini")


# Initialize Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Clear Chat
if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()


# Display Messages
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# User Input
user_input = st.chat_input("Type your message...")


if user_input:

    # User message
    with st.chat_message("user"):
        st.markdown(user_input)


    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })


    # Create Prompt
    prompt = ""

    for msg in st.session_state.chat_history:
        prompt += f"{msg['role']}: {msg['content']}\n"


    # Gemini Response
    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        answer = response.text


    except Exception as e:
        answer = f"Error: {e}"


    # Assistant Message
    with st.chat_message("assistant"):
        st.markdown(answer)


    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })