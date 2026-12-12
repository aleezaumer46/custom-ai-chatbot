# 🤖 Custom AI Chatbot (Groq + Llama)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-Llama_3.1%2F3.3-F55036?style=flat-square)
![Pytest](https://img.shields.io/badge/Tests-Pytest_Passing-22C55E?style=flat-square&logo=pytest&logoColor=white)

A conversational Generative AI chatbot built with **Python**, **Streamlit**, and the **Groq API**, featuring structured multi-turn conversation memory, customizable system personas, model switching, and temperature control.

---

## 📸 Screenshots

### Live Chat Interface & Sidebar Controls
![Custom AI Chatbot UI](images/chatbot-ui.png)

### Multi-Turn Conversation Demo
![Custom AI Chatbot Conversation Demo](images/chatbot-demo.png)

---

## ✨ Features

- **Fast LLM Inference via Groq:** Supports `llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, and `qwen/qwen3-32b`.
- **Structured Multi-Turn Memory:** Preserves conversation context across turns using proper `system`, `user`, and `assistant` message roles.
- **Customizable System Persona & Temperature:** Adjust assistant behavior and creativity in real time from the sidebar.
- **Flexible Key Configuration:** Reads `GROQ_API_KEY` from `.env` or allows secure input directly in the sidebar.
- **Session Controls:** One-click Clear Chat reset.

---

## 📂 Project Structure

```text
custom-ai-chatbot/
├── app.py                 # Main Streamlit chatbot application
├── tests/
│   └── test_chatbot.py    # Unit tests for message formatting
├── images/
│   ├── chatbot-ui.png     # Live Streamlit UI screenshot
│   └── chatbot-demo.png   # Multi-turn conversation screenshot
├── pytest.ini             # Pytest configuration
├── requirements.txt       # Project dependencies
├── .env.example           # Sample environment variables
├── .gitignore             # Ignored files
└── README.md              # Documentation
```

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aleezaumer46/custom-ai-chatbot.git
   cd custom-ai-chatbot
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your Groq API key:**
   ```bash
   copy .env.example .env
   ```
   Set `GROQ_API_KEY=your_groq_api_key_here` in `.env` (or enter it in the sidebar when running).

5. **Run the application:**
   ```bash
   streamlit run app.py
   ```

---

## 🧪 Running Tests

```bash
pytest -v
```

---

## 👩‍💻 Author

**Aleeza Umer** — BSAI Student | AI & Machine Learning Enthusiast  
GitHub: [@aleezaumer46](https://github.com/aleezaumer46)
