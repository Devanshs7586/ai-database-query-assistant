# 🚀 NLP Text-to-SQL Assistant

AI-powered application that converts natural language queries into SQL and retrieves results from a database in real time.

---

## ✨ Overview

This project demonstrates how Natural Language Processing (NLP) can be used to interact with structured databases without writing SQL manually.

Users can simply type queries like:
<img width="1071" height="704" alt="Screenshot 2026-03-17 150449" src="https://github.com/user-attachments/assets/202c12e2-c46b-4677-b2bd-f8e358b24c71" />

> "What is salary of Dev?"

and the system will:
1. Convert the question into SQL  
2. Execute it on a database  
3. Return the result instantly  

---

## 🧠 Features

- 🔹 Natural Language → SQL conversion  
- 🔹 Uses LLM (LLaMA 3 via Ollama)  
- 🔹 SQLite database integration  
- 🔹 Interactive UI built with Streamlit  
- 🔹 Dynamic query generation  
- 🔹 Real-time result fetching  

---

## 🏗️ Tech Stack

- **Frontend:** Streamlit  
- **Backend:** Python  
- **LLM:** LLaMA 3 (Ollama)  
- **Framework:** LangChain  
- **Database:** SQLite  

---

## 📂 Project Structure


CHAT_BOT/
│
├── frontend.py # Streamlit UI
├── backend.py # NLP → SQL logic
├── database.py # Database setup
├── company.db # SQLite database
├── requirements.txt # Dependencies
└── README.md # Project documentation


---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/nlp-text-to-sql-assistant.git
cd nlp-text-to-sql-assistant
2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install dependencies
pip install -r requirements.txt
4. Install & Run Ollama (Required)

Download Ollama:
👉 https://ollama.com

Then run:

ollama run llama3
5. Run the application
streamlit run frontend.py
