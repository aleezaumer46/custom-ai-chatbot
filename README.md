# 🤖 Custom AI Chatbot using Groq + Llama

## 📌 Project Overview

This project is a **Generative AI Chatbot** built using **Python, Streamlit, and Groq API**.
The chatbot uses the **Llama language model** to generate human-like responses and provides an interactive chat experience through a web interface.

This project demonstrates the integration of Large Language Models (LLMs), API handling, environment variables, and AI application deployment.

---

## ✨ Features

* 🤖 AI-powered conversational chatbot
* ⚡ Fast responses using Groq API
* 🧠 Llama 3.1 language model integration
* 💬 Real-time chat interaction
* 📝 Maintains chat history during the session
* 🗑️ Clear chat functionality
* 🌐 Deployed using Streamlit Cloud
* 🔐 Secure API key management using environment variables

---

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **Groq API**
* **Llama 3.1 Model**
* **python-dotenv**
* **Git & GitHub**

---

## 📂 Project Structure

```
custom-ai-chatbot/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
├── .env.example           # Sample environment variables file
├── .gitignore             # Ignored files
├── images/                # Project screenshots
└── check_models.py        # Model checking script
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AleezaUmer/custom-ai-chatbot.git
```

### 2. Navigate to Project Folder

```bash
cd custom-ai-chatbot
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

**Windows:**

```bash
venv\Scripts\activate
```

---

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 5. Setup API Key

Create a `.env` file in the project folder:

```
GROQ_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Groq API key.

---

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The chatbot will open in your browser.

---

## 🖼️ Screenshot

![Custom AI Chatbot Screenshot](images/chatbot.png)

---

## 🔐 Security

* API keys are stored using environment variables.
* Sensitive files like `.env` are ignored using `.gitignore`.
* No API keys are uploaded to GitHub.

---

## 🚀 Future Improvements

* Add conversation memory using a database
* Add voice input/output support
* Add document upload and question-answering feature
* Improve chatbot UI design
* Add multiple AI model selection

---

## 👩‍💻 Author

**Aleeza Umer**

BSAI Student | Artificial Intelligence & Machine Learning Enthusiast

GitHub:
https://github.com/AleezaUmer

---

## ⭐ Acknowledgements

* Groq API
* Llama Language Model
* Streamlit Community
