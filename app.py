import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

st.set_page_config(
    page_title="Custom AI Chatbot",
    page_icon="🤖"
)

# Load Environment Variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

st.write("API Key Loaded:", api_key is not None)

if not api_key:
    st.error("Gemini API Key not found. Please check your .env file.")
    st.stop()

# Configure Gemini
genai.configure(api_key=api_key)

# Load Model
model = genai.GenerativeModel("gemini-flash-latest")

# Streamlit UI
st.title("🤖 Custom AI Chatbot")
st.write("Powered by Google Gemini")

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()

# Initialize Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display Previous Messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
user_input = st.chat_input("Type your message...")

# If User Enters a Message
if user_input:

    # Show User Message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save User Message
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    # Prepare Conversation
    conversation = ""

    for message in st.session_state.chat_history:
        conversation += f"{message['role']}: {message['content']}\n"

    # Generate AI Response
    response = model.generate_content(conversation)

    # Show AI Response
    with st.chat_message("assistant"):
        st.markdown(response.text)

    # Save AI Response
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": response.text
    })