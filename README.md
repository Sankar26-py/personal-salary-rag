# 💰 Personal Salary RAG Chatbot

A personal **Retrieval-Augmented Generation (RAG)** chatbot that allows users to upload salary payslips and ask natural-language questions about their salary history.

The application extracts text from salary PDFs, splits the text into chunks, generates embeddings using Sentence Transformers, stores them in a persistent FAISS vector index, filters retrieved information using salary month/year metadata, and uses a local **Ollama LLM** to generate answers strictly from the retrieved salary context.

The project provides **both FastAPI and Flask implementations** over the same shared RAG service layer.

The Flask implementation also provides a web-based chatbot UI with **PDF upload and selectable local LLM models**.

---

## 🚀 Features

- 📄 Upload salary PDF documents
- 🔍 Extract text from payslips using PyMuPDF
- ✂️ Split extracted text into overlapping chunks
- 🧠 Generate embeddings using Sentence Transformers
- 📦 Store embeddings using FAISS
- 💾 Persist FAISS index and `metadata.json`
- 🗂️ Support multiple salary PDFs
- 📅 Detect salary month and year from documents
- 🎯 Filter retrieval using month/year metadata
- 🔎 Retrieve multiple relevant chunks for better salary answers
- 🧠 Limit retrieved context to reduce local LLM memory usage
- 🤖 Generate answers using local Ollama LLM
- 🛡️ Prompt the LLM to avoid salary hallucinations
- ⚡ FastAPI REST API
- 🌐 Flask REST API
- 💬 Flask-based chatbot UI
- 📤 Upload salary PDFs directly from the chatbot UI
- 🔀 Select the LLM model directly from the chatbot UI
- 🦙 Support Llama 3.2
- 🔬 Support Phi-4 Mini
- 💎 Support Gemma 3 4B
- 📚 FastAPI Swagger/OpenAPI documentation

---

## 🏗️ Architecture

```text
                         Salary PDF
                             │
                             ▼
                 ┌──────────────────────┐
                 │ FastAPI / Flask      │
                 │ Upload API / UI      │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │       PyMuPDF        │
                 │    Text Extraction   │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │       Chunking       │
                 │ Overlapping Chunks   │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Sentence Transformers│
                 │     Embeddings       │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │        FAISS         │
                 │   Vector Retrieval   │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   metadata.json      │
                 │ Month / Year / Source│
                 └──────────┬───────────┘
                            │
                            ▼
                    Relevant Context
                            │
                            ▼
                 ┌──────────────────────┐
                 │       Ollama         │
                 │ Selectable LLM Model │
                 └──────────┬───────────┘
                            │
                            ▼
                       Final Answer
````

### Chat UI flow

```text
Browser
   │
   ▼
Flask Chat UI
   │
   ├── Upload Salary PDF
   │       │
   │       ▼
   │   POST /documents/upload
   │
   ├── Select LLM
   │       │
   │       ▼
   │   Qwen / Llama / Phi / Gemma
   │
   └── Ask Question
           │
           ▼
        POST /chat
           │
           ▼
    Shared RAG Services
           │
           ├── Query Metadata
           ├── FAISS Retrieval
           ├── Context Limiting
           ├── metadata.json
           └── Ollama
           │
           ▼
       JSON Response
           │
           ▼
        Chat UI
```

---

## 🛠️ Tech Stack

| Technology            | Purpose                              |
| --------------------- | ------------------------------------ |
| Python                | Programming language                 |
| FastAPI               | REST API implementation              |
| Flask                 | REST API + chatbot UI implementation |
| PyMuPDF               | PDF text extraction                  |
| Sentence Transformers | Text embeddings                      |
| FAISS                 | Vector similarity search             |
| Ollama                | Local LLM inference                  |
| Llama 3.2             | Fast local LLM                       |
| Phi-4 Mini            | Reasoning-oriented local LLM         |
| Gemma 3 4B            | Quality-oriented local LLM           |
| Pydantic              | FastAPI request validation           |
| Uvicorn               | FastAPI ASGI server                  |
| HTML/CSS/JavaScript   | Chatbot frontend                     |
| Git                   | Version control                      |

---

## 📂 Project Structure

```text
personal-salary-rag/
│
├── app/
│   ├── __init__.py
│   ├── fastapi_app.py
│   ├── flask_app.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── pdf_service.py
│       ├── chunking_service.py
│       ├── embedding_service.py
│       ├── vector_store.py
│       ├── metadata_service.py
│       ├── query_service.py
│       ├── llm_service.py
│       └── rag_service.py
│
├── templates/
│   └── chat.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── chat.js
│
├── data/
│   ├── documents/
│   │   └── *.pdf
│   │
│   └── vector_store/
│       ├── salary.index
│       └── metadata.json
│
├── tests/
│
├── .gitignore
├── requirements.txt
└── README.md
```

> Salary PDFs, generated FAISS files, metadata, virtual environments, and other personal/local files should not be committed to GitHub.

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/personal-salary-rag.git
cd personal-salary-rag
```

## 2. Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

```bash
python -m venv venv
source venv/bin/activate
```

## 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

---

# 🤖 Ollama Setup

Install Ollama and make sure the Ollama service is running.

Pull the models used by the application:

```bash
ollama pull llama3.2
ollama pull phi4-mini
ollama pull gemma3:4b
```

Check installed models:

```bash
ollama list
```

The application currently supports:

```text
llama3.2:latest
phi4-mini:latest
gemma3:4b
```

---

# 🧠 Model Selection

The Flask chatbot UI provides a model dropdown so the user can choose which local Ollama model generates the answer.

### Available models

| UI Option              | Ollama Model       | Purpose                      |
| ---------------------- | ------------------ | ---------------------------- |
| Llama 3.2 — Fast       | `llama3.2:latest`  | Fast responses               |
| Phi-4 Mini — Reasoning | `phi4-mini:latest` | Reasoning-oriented responses |
| Gemma 3 4B — Quality   | `gemma3:4b`        | Quality-oriented responses   |

The model selection affects only the **LLM generation layer**.

The following remain unchanged:

```text
PDF extraction
    ↓
Chunking
    ↓
Embeddings
    ↓
FAISS retrieval
    ↓
Metadata filtering
    ↓
Retrieved context
```

Only the final LLM is selected dynamically.

---

# 📄 Add Salary Documents

Salary PDFs can be added in two ways.

## Option 1 — Place PDFs in the documents directory

Place your salary PDFs inside:

```text
data/documents/
```

Example:

```text
data/documents/
├── January_2026.pdf
├── February_2026.pdf
├── March_2026.pdf
├── April_2026.pdf
├── May_2026.pdf
├── June_2026.pdf
└── July_2026.pdf
```

## Option 2 — Upload directly from the Flask chatbot

The Flask UI provides:

```text
📎 Upload Salary PDF
```

Select a PDF from the browser.

The upload process is:

```text
PDF
 ↓
POST /documents/upload
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
FAISS Index
 ↓
metadata.json
```

After successful upload, the UI displays the uploaded filename and indexed chunk count.

---

# ▶️ Run with FastAPI

From the project root:

```bash
uvicorn app.fastapi_app:app --reload
```

API:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

# 🌐 Run with Flask

From the project root:

```bash
python -m app.flask_app
```

Open the chatbot UI:

```text
http://127.0.0.1:8000/
```

The Flask implementation serves:

* Chatbot UI
* PDF upload UI
* Model selection UI
* `/chat` API
* `/documents/upload` API
* `/models` API
* `/health` API
* `/debug/<month>/<year>` API

---

# 🔌 API Endpoints

Both FastAPI and Flask expose the core API functionality.

## Health Check

```http
GET /health
```

Example:

```json
{
    "status": "healthy",
    "framework": "Flask",
    "indexed_chunks": 21
}
```

FastAPI returns the same information with its framework value set to `FastAPI`.

---

## Upload Salary PDF

```http
POST /documents/upload
```

Upload a PDF using multipart form data.

Field:

```text
file = April_2026.pdf
```

The application performs:

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
FAISS Index
 ↓
Metadata
```

### Test with curl

```bash
curl -X POST http://127.0.0.1:8000/documents/upload -F "file=@April_2026.pdf"
```

> `/documents/upload` is a POST API endpoint. Opening it directly in a browser sends a GET request and can result in `405 Method Not Allowed`. Use the Flask upload button, Postman, or `curl`.

---

## Chat

```http
POST /chat
```

Request:

```json
{
    "question": "What was my April 2026 salary?",
    "model": "qwen"
}
```

Example response:

```json
{
    "question": "What was my April 2026 salary?",
    "model": "qwen3:4b",
    "answer": "Your April 2026 salary (Net Pay) was ₹39,957.00.",
    "sources": [
        {
            "source": "April_2026.pdf",
            "month": "April",
            "year": 2026
        }
    ]
}
```

The `model` field can be:

```text
llama
phi
gemma
```

---

## Available Models

```http
GET /models
```

Example:

```json
{
    "models": {
        "llama": "llama3.2:latest",
        "phi": "phi4-mini:latest",
        "gemma": "gemma3:4b"
    }
}
```

---

## Debug Salary Document

```http
GET /debug/April/2026
```

This endpoint is useful during development to inspect the chunks stored for a particular salary month.

Example:

```json
{
    "month": "April",
    "year": 2026,
    "chunk_count": 3,
    "chunks": [
        {
            "text": "...",
            "source": "April_2026.pdf",
            "month": "April",
            "year": 2026
        }
    ]
}
```

---

# 💬 Example Questions

```text
What was my April salary?
```

```text
What was my basic salary in May?
```

```text
How much was deducted from my June salary?
```

```text
What was my net salary in April?
```

```text
What was my total earnings in April?
```

```text
What was my variable or performance pay?
```

The chatbot is designed to understand natural-language salary questions and retrieve the relevant salary information from the uploaded payslips.

---

# 🔍 RAG Pipeline

## 1. Document Ingestion

```text
Salary PDF
    ↓
PyMuPDF
    ↓
Extracted Text
```

## 2. Chunking

```text
Extracted Text
    ↓
500-character chunks
    ↓
100-character overlap
```

## 3. Embeddings

```text
Text Chunks
    ↓
Sentence Transformers
    ↓
Vector Embeddings
```

## 4. Vector Storage

```text
Embeddings
    ↓
FAISS
    ↓
salary.index
```

Metadata is stored separately:

```text
metadata.json
```

## 5. Query Processing

For a question such as:

```text
What was my April salary?
```

the query metadata layer extracts:

```json
{
    "month": "April",
    "year": 2026
}
```

## 6. Retrieval

```text
Question
    ↓
Question Embedding
    ↓
FAISS Search
    ↓
Month/Year Filtering
    ↓
Top Relevant Chunks
```

The application retrieves multiple candidates, applies metadata filtering, and limits the final retrieved set to the most relevant chunks.

The current retrieval configuration uses:

```text
FAISS candidates → 50
Final retrieved chunks → 4
Maximum text per chunk → 2000 characters
```

This keeps the context focused and reduces unnecessary local LLM memory usage.

## 7. Generation

```text
Question
    +
Retrieved Salary Context
    ↓
Selected Ollama Model
    ↓
Final Answer
```

The Ollama generation layer currently uses:

```text
num_ctx = 4096
temperature = 0
```

This is intentionally kept moderate for faster local inference and to avoid excessive KV-cache memory allocation.

---

# 🗂️ Metadata

Each retrieved chunk contains metadata similar to:

```json
{
    "source": "April_2026.pdf",
    "month": "April",
    "year": 2026
}
```

This allows questions to be narrowed to a specific salary period.

For example:

```text
What was my April salary?
```

becomes:

```text
month = April
year = 2026
```

before retrieval.

---

# 💾 Persistent FAISS Storage

The vector store uses:

```text
data/vector_store/
├── salary.index
└── metadata.json
```

`salary.index` stores the FAISS vector index.

`metadata.json` stores the corresponding text chunks and document metadata.

This allows the application to persist the RAG data locally.

---

# 🧠 LLM Context and Memory Optimization

Local LLMs can consume significant memory when very large context windows are used.

This project therefore limits the amount of information sent to the selected Ollama model.

Current configuration:

```text
FAISS search candidates       : 50
Final retrieved chunks        : 4
Maximum characters per chunk  : 2000
Ollama context window         : 4096 tokens
Temperature                   : 0
```

The goal is to provide enough salary context for accurate answers without unnecessarily increasing local CPU/RAM usage.

---

# 🛡️ Hallucination Prevention

Salary information is sensitive, so the LLM prompt instructs the model to:

* Answer only from the retrieved salary context
* Use exact salary amounts found in the context
* Never invent salary values
* Never guess missing information
* Return a not-found response when information is unavailable
* Treat "salary" as Net Pay when the user does not specify another salary component
* Keep responses concise

Example:

```text
Question:
What was my December 2025 salary?
```

If the relevant information is unavailable:

```text
I couldn't find that information in your salary documents.
```

---

# 🔐 Security

Salary payslips contain personal financial information.

Do **not** commit the following to GitHub:

```text
data/documents/
data/vector_store/
venv/
.env
__pycache__/
*.pyc
```

The repository should contain only the application source code and non-sensitive configuration.

---

# 🧠 Why FAISS + metadata.json?

This project intentionally uses local file-based vector storage instead of SQLite or PostgreSQL.

```text
FAISS
  ↓
Vector similarity search

metadata.json
  ↓
Text + source + month + year
```

This keeps the project lightweight and focused on learning the RAG architecture.

A relational database is not required for the current personal salary use case.

---

# 🌐 FastAPI vs Flask

The project demonstrates the same RAG backend exposed through two Python web frameworks.

### FastAPI

Best for:

* REST APIs
* Automatic OpenAPI documentation
* Pydantic validation
* Modern API development
* Async support

Run:

```bash
python -m uvicorn app.fastapi_app:app --reload
```

### Flask

Best for:

* Lightweight web applications
* Simple REST APIs
* Server-rendered HTML
* Learning traditional Python web development
* Building the chatbot UI

Run:

```bash
python -m app.flask_app
```

The Flask version provides:

* Web chatbot
* PDF upload
* Model selection
* Chat API

Both implementations reuse:

```text
app/services/
```

so the RAG logic is not duplicated.

---

# 📈 Future Improvements

Possible future enhancements:

* [ ] Conversation history
* [ ] Streaming LLM responses
* [ ] Better PDF/table extraction
* [ ] Automatic salary field extraction
* [ ] Salary comparison between months
* [ ] Salary trend analysis
* [ ] Better document deduplication
* [ ] Incremental FAISS indexing
* [ ] User authentication
* [ ] User-specific salary documents
* [ ] Docker deployment
* [ ] Cloud deployment

---

# 🎯 Project Goal

The goal is to build a personal AI salary assistant that can retrieve information from multiple payslips and answer salary-related questions using RAG.

Instead of manually opening:

```text
January PDF
February PDF
March PDF
April PDF
May PDF
June PDF
July PDF
```

the user can ask:

```text
What was my April salary?
```

and receive an answer based on the relevant salary document.

The Flask UI also allows the user to:

```text
Upload a new salary PDF
        ↓
Select an LLM
        ↓
Ask a question
        ↓
Receive an answer with source information
```

---

# 👨‍💻 Author

**Sankar K**

Python Backend Developer

### Core Technologies

```text
Python
FastAPI
Flask
RAG
FAISS
Sentence Transformers
Ollama
Qwen3
Llama 3.2
Phi-4 Mini
Gemma 3
PyMuPDF
HTML
CSS
JavaScript
```

---

## 📄 License

This project is intended for personal learning and portfolio purposes.

````