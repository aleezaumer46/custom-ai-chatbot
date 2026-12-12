import os
from typing import Dict, List

from dotenv import load_dotenv
from groq import Groq
import streamlit as st


SUPPORTED_MODELS = [
    "llama-3.1-8b-instant",
    "llama-3.3-70b-versatile",
    "qwen/qwen3-32b",
]


def build_chat_messages(
    chat_history: List[Dict[str, str]],
    system_prompt: str = "",
) -> List[Dict[str, str]]:
    """Build structured OpenAI/Groq chat messages from session history."""
    messages: List[Dict[str, str]] = []
    if system_prompt.strip():
        messages.append({"role": "system", "content": system_prompt.strip()})

    for msg in chat_history:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        if role in {"user", "assistant", "system"} and content:
            messages.append({"role": role, "content": content})
    return messages


def main() -> None:
    load_dotenv()

    st.set_page_config(
        page_title="Custom AI Chatbot",
        page_icon="🤖",
        layout="centered",
    )

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    with st.sidebar:
        st.header("⚙️ Chatbot Settings")
        api_key = st.text_input(
            "Groq API Key",
            value=os.getenv("GROQ_API_KEY", ""),
            type="password",
            help="Loaded from .env if set, or paste your Groq API key here.",
        )
        model_name = st.selectbox("Model", SUPPORTED_MODELS, index=0)
        system_prompt = st.text_area(
            "System Persona",
            value="You are a helpful, concise, and knowledgeable AI assistant.",
            height=90,
        )
        temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)

        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

        st.divider()
        st.caption(f"⚡ Powered by Groq + {model_name}")

    st.title("🤖 Custom AI Chatbot")
    st.write("Conversational AI assistant powered by Groq & Llama.")

    if not st.session_state.chat_history:
        st.info("👋 Ask any question below to start a conversation!")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Type your message...")
    if user_input:
        with st.chat_message("user"):
            st.markdown(user_input)

        st.session_state.chat_history.append({"role": "user", "content": user_input})

        if not api_key.strip():
            answer = "⚠️ Groq API Key not found. Add `GROQ_API_KEY` to `.env` or enter it in the sidebar."
        else:
            messages = build_chat_messages(st.session_state.chat_history, system_prompt)
            try:
                client = Groq(api_key=api_key.strip())
                response = client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    temperature=temperature,
                )
                answer = response.choices[0].message.content or ""
            except Exception as exc:
                answer = f"Error generating response: {exc}"

        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.chat_history.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
