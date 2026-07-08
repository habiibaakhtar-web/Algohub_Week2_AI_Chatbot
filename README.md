# 🤖 AI Chatbot using Streamlit & FastAPI

An AI-powered chatbot built with **Streamlit** for the frontend and **FastAPI** for the backend. The chatbot uses the **Groq API** to generate intelligent responses and includes conversation history, chat management, and streaming responses.

---

## ✨ Features

- 💬 Interactive chatbot interface
- ⚡ FastAPI backend
- 🤖 Groq LLM integration
- 📝 Chat history saved in JSON
- ✏️ Rename chat conversations
- 🗑️ Delete chat history
- ➕ Create new chats
- 🌊 Streaming AI responses
- ⚙️ Adjustable system prompt
- 🌡️ Temperature control
- 🔢 Max token control

---

## 🛠️ Tech Stack

- Python
- Streamlit
- FastAPI
- Groq API
- Requests
- JSON

---

## 📂 Project Structure

```text
Algohub_Week2_AI_Chatbot/
│
├── app/
│   ├── __init__.py
│   ├── api.py
│   └── llm_backend.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project folder:

```bash
cd Algohub_Week2_AI_Chatbot
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Groq API key:

```text
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

### Start the FastAPI backend

```bash
uvicorn app.api:app --reload
```

### Start the Streamlit frontend

```bash
streamlit run main.py
```

---

## 📸 Demo

https://algoappweek2aichatbot-vpsagt8tae8tq4jtbvfbgn.streamlit.app/

---

## 📜 License

This project was developed as part of the **AlgoHub AI Internship - Week 2 Project**.