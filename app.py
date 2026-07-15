import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Page Config
st.set_page_config(
    page_title="Custom AI Chatbot",
    page_icon="🤖"
)

# Load Environment Variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API Key not found.")
    st.stop()

# Groq Client
client = Groq(api_key=api_key)


# UI
st.title("🤖 Custom AI Chatbot")
st.write("Powered by Groq + Llama")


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
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response.choices[0].message.content

    except Exception as e:
        answer = f"Error: {e}"


    with st.chat_message("assistant"):
        st.markdown(answer)


    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })