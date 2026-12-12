# Custom AI Chatbot

A conversational AI chatbot built with **Python**, **Streamlit**, and the **Groq API**. It keeps track of your conversation across turns using structured chat messages and lets you tweak the model, system persona, and temperature directly from the sidebar.

## Screenshots

![Custom AI Chatbot Interface](images/chatbot-ui.png)

![Custom AI Chatbot Conversation Demo](images/chatbot-demo.png)

## Highlights

- Switch between `llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, and `qwen/qwen3-32b`.
- Customize the assistant's system persona and temperature live in the sidebar.
- Proper multi-turn memory (`system`, `user`, `assistant` message history) plus a one-click **Clear Chat** button.
- Reads `GROQ_API_KEY` from `.env` or lets you paste it straight into the sidebar.

## Running locally

```bash
git clone https://github.com/aleezaumer46/custom-ai-chatbot.git
cd custom-ai-chatbot
python -m venv .venv
.venv\Scripts\activate   # on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set `GROQ_API_KEY`, then launch Streamlit:

```bash
streamlit run app.py
```

## Tests

```bash
pytest -v
```
