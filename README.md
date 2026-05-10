# RAG Analytics Assistant

A Retrieval-Augmented Generation (RAG) based analytics assistant built using FastAPI, FAISS, Sentence Transformers, and OpenRouter LLMs.

This project allows users to:

* Ask questions in natural language
* Retrieve relevant documents using vector search
* Generate SQL queries automatically
* Get AI-generated answers from retrieved context
* Perform semantic search using embeddings

---

# Features

* FastAPI backend API
* FAISS vector database
* SentenceTransformer embeddings
* OpenRouter LLM integration
* Natural Language to SQL conversion
* Retrieval-Augmented Generation (RAG)
* Swagger API documentation

---

# Project Structure

```bash
rag-analytics-assistant/
│
├── app.py
├── requirements.txt
├── .env
│
├── rag/
│   ├── retriever.py
│   ├── embedder.py
│   ├── router.py
│   └── vectorstore/
│       ├── faiss.index
│       ├── metadata.pkl
│       └── documents.pkl
│
├── llm/
│   ├── synthesizer.py
│   └── sentiment.py
│
├── sql/
│   ├── nl_to_sql.py
│   └── sql_engine.py
│
└── data/
```

---

# Technologies Used

* Python
* FastAPI
* FAISS
* Sentence Transformers
* OpenRouter API
* SQLite
* Uvicorn
* NumPy
* Pickle

---

# Installation

## 1. Clone Repository

```bash
git clone <your-repo-url>
cd rag-analytics-assistant
```

---

## 2. Create Virtual Environment

### Using Conda

```bash
conda create -n rag_env python=3.10
conda activate rag_env
```

### OR Using venv

```bash
python -m venv venv
venv\Scripts\activate
```

---

# Install Requirements

```bash
pip install -r requirements.txt
```

---

# Required Packages

```bash
pip install fastapi uvicorn sentence-transformers faiss-cpu numpy pandas python-dotenv openai
```

---

# OpenRouter API Setup

## 1. Create Account

Visit:

[https://openrouter.ai](https://openrouter.ai)

---

## 2. Generate API Key

Go to:

[https://openrouter.ai/keys](https://openrouter.ai/keys)

Create a new API key.

---

## 3. Create .env File

Inside project root:

```env
OPENROUTER_API_KEY=sk-or-v1-your_api_key
```

---

# Running the Project

Start FastAPI server:

```bash
uvicorn app:app --reload --port 8001
```

---

# Open Swagger UI

Open browser:

```bash
http://127.0.0.1:8001/docs
```

---

# Example API Request

POST request:

```json
{
  "query": "Show negative customer reviews"
}
```

---

# Example Workflow

1. User asks question
2. Query converted into embeddings
3. FAISS retrieves similar documents
4. LLM generates answer
5. SQL query generated if needed
6. Final response returned

---

# Example Models

## OpenRouter Free Models

```python
model="meta-llama/llama-3-8b-instruct:free"
```

Other models:

```python
model="mistralai/mistral-7b-instruct"
```

---

# Sample OpenRouter Client

```python
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)
```

---

# Common Errors and Fixes

## 1. Missing Authentication Header

Cause:

* API key not loaded
* Wrong .env location

Fix:

```env
OPENROUTER_API_KEY=sk-or-v1-xxxx
```



## 2. 404 Model Not Found

Cause:

* Wrong model name

Fix:

Use:

```python
model="meta-llama/llama-3-8b-instruct:free"
```



## 3. Protobuf Version Error

Fix:

```bash
pip install protobuf==5.29.3
```


## 4. FAISS Import Error

Fix:

```bash
pip install faiss-cpu
```



# Future Improvements

* Streamlit frontend
* Dashboard analytics
* PDF upload support
* Multi-database support
* User authentication
* Chat history
* Real-time analytics



# Author

Developed as an AI/ML + Full Stack project for analytics and intelligent retrieval systems.



# License
This project is for educational and learning purposes.
