# 💰 Personal Salary RAG Chatbot

A personal **Retrieval-Augmented Generation (RAG)** chatbot that allows
users to upload salary payslips and ask natural-language questions about
their salary history.

The application extracts text from salary PDFs, splits the text into
chunks, generates embeddings using Sentence Transformers, stores them in
a persistent FAISS vector index, filters retrieved information using
salary month/year metadata, and uses a local **Ollama LLM** to generate
answers strictly from the retrieved salary context.

The project provides **both FastAPI and Flask implementations** over the
same shared RAG service layer.

------------------------------------------------------------------------

## 🚀 Features

-   📄 Upload salary PDF documents
-   🔍 Extract text from payslips using PyMuPDF
-   ✂️ Split extracted text into overlapping chunks
-   🧠 Generate embeddings using Sentence Transformers
-   📦 Store embeddings using FAISS
-   💾 Persist FAISS index and `metadata.json`
-   🗂️ Support multiple salary PDFs
-   📅 Detect salary month and year from documents
-   🎯 Filter retrieval using month/year metadata
-   🔎 Retrieve multiple relevant chunks for better salary answers
-   🤖 Generate answers using local Ollama LLM
-   🛡️ Prompt the LLM to avoid salary hallucinations
-   🔗 Return source document information
-   ⚡ FastAPI REST API
-   🌐 Flask REST API
-   💬 Flask-based chatbot UI
-   📚 FastAPI Swagger/OpenAPI documentation

------------------------------------------------------------------------

## 🏗️ Architecture

``` text
                         Salary PDF
                             │
                             ▼
                 ┌──────────────────────┐
                 │ FastAPI / Flask      │
                 │ Upload API           │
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
                 │    llama3.2:latest   │
                 └──────────┬───────────┘
                            │
                            ▼
                       Final Answer
```

### Chat UI flow

``` text
Browser
   │
   ▼
Flask Chat UI
   │
   │ POST /chat
   ▼
Flask API
   │
   ▼
Shared RAG Services
   │
   ├── Query Metadata
   ├── FAISS Retrieval
   ├── metadata.json
   └── Ollama
   │
   ▼
JSON Response
   │
   ▼
Chat UI
```

------------------------------------------------------------------------

## 🛠️ Tech Stack
``` text
  Technology              Purpose
  ----------------------- --------------------------------------
  Python                  Programming language
  FastAPI                 REST API implementation
  Flask                   REST API + chatbot UI implementation
  PyMuPDF                 PDF text extraction
  Sentence Transformers   Text embeddings
  FAISS                   Vector similarity search
  Ollama                  Local LLM inference
  Llama 3.2               Local language model
  Pydantic                FastAPI request validation
  Uvicorn                 FastAPI ASGI server
  HTML/CSS/JavaScript     Chatbot frontend
  Git                     Version control
```
------------------------------------------------------------------------

## 📂 Project Structure

``` text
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
├── .gitignore
├── requirements.txt
└── README.md
```

> Salary PDFs, generated FAISS files, metadata, virtual environments,
> and other personal/local files should not be committed to GitHub.

------------------------------------------------------------------------

# ⚙️ Installation

## 1. Clone the repository

``` bash
git clone https://github.com/YOUR_USERNAME/personal-salary-rag.git
cd personal-salary-rag
```

## 2. Create a virtual environment

### Windows

``` bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

``` bash
python -m venv venv
source venv/bin/activate
```

## 3. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

------------------------------------------------------------------------

# 🤖 Ollama Setup

Install Ollama and make sure the Ollama service is running.

Pull the model used by the application:

``` bash
ollama pull llama3.2
```

Check installed models:

``` bash
ollama list
```

Test the model:

``` bash
ollama run llama3.2
```

Then exit:

``` text
/bye
```

The Python application communicates with Ollama through the official
Python client.

------------------------------------------------------------------------

# 📄 Add Salary Documents

Place your salary PDFs inside:

``` text
data/documents/
```

Example:

``` text
data/documents/
├── January_2026.pdf
├── February_2026.pdf
├── March_2026.pdf
├── April_2026.pdf
├── May_2026.pdf
├── June_2026.pdf
└── July_2026.pdf
```

The application processes the documents when the RAG service is
initialized or when documents are uploaded through the API.

------------------------------------------------------------------------

# ▶️ Run with FastAPI

From the project root:

``` bash
python -m uvicorn app.fastapi_app:app --reload
```

API:

``` text
http://127.0.0.1:8000
```

Swagger documentation:

``` text
http://127.0.0.1:8000/docs
```

ReDoc:

``` text
http://127.0.0.1:8000/redoc
```

------------------------------------------------------------------------

# 🌐 Run with Flask

From the project root:

``` bash
python -m app.flask_app
```

Open the chatbot UI:

``` text
http://127.0.0.1:8000/
```

The Flask implementation serves:

-   Chatbot UI
-   `/chat` API
-   `/documents/upload` API
-   `/health` API
-   `/debug/<month>/<year>` API

------------------------------------------------------------------------

------------------------------------------------------------------------

# 📤 Upload Salary PDFs from the Chatbot UI

The Flask chatbot UI also supports uploading salary PDFs directly from
the browser.

Click:

``` text
📎 Upload Salary PDF
```

Select a salary PDF and the application will send it to:

``` http
POST /documents/upload
```

The uploaded document is then processed through the RAG pipeline:

``` text
Salary PDF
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

After successful processing, the UI displays the uploaded filename and
the number of indexed chunks.

This means salary documents do not need to be uploaded manually through
Postman when using the Flask chatbot UI.

### Upload API

The upload endpoint accepts:

``` http
POST /documents/upload
```

with `multipart/form-data`.

Field:

``` text
file = April_2026.pdf
```

### Important

Opening `/documents/upload` directly in a browser sends a `GET` request,
while the endpoint requires `POST`. Use the chatbot's **Upload Salary
PDF** button, Postman, or `curl` to upload a document.

Example using `curl`:

``` bash
curl -X POST http://127.0.0.1:8000/documents/upload -F "file=@April_2026.pdf"
```

------------------------------------------------------------------------

# 🔌 API Endpoints

Both FastAPI and Flask expose the core API functionality.

## Health Check

``` http
GET /health
```

Example:

``` json
{
    "status": "healthy",
    "framework": "Flask",
    "indexed_chunks": 21
}
```

FastAPI returns the same information with its framework value set to
`FastAPI`.

------------------------------------------------------------------------

## Upload Salary PDF

``` http
POST /documents/upload
```

Upload a PDF using multipart form data.

Field:

``` text
file = April_2026.pdf
```

The application performs:

``` text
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

------------------------------------------------------------------------

## Chat

``` http
POST /chat
```

Request:

``` json
{
    "question": "What was my April 2026 salary?"
}
```

Example response:

``` json
{
    "question": "What was my April 2026 salary?",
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

------------------------------------------------------------------------

## Debug Salary Document

``` http
GET /debug/April/2026
```

This endpoint is useful during development to inspect the chunks stored
for a particular salary month.

Example:

``` json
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

------------------------------------------------------------------------

# 💬 Example Questions

``` text
What was my April salary?
```

``` text
What was my basic salary in May?
```

``` text
How much was deducted from my June salary?
```

``` text
What was my net salary in April?
```

``` text
What was my total earnings in April?
```

``` text
What was my variable or performance pay?
```

The chatbot is designed to understand natural-language salary questions
and retrieve the relevant salary information from the uploaded payslips.

------------------------------------------------------------------------

# 🔍 RAG Pipeline

## 1. Document Ingestion

``` text
Salary PDF
    ↓
PyMuPDF
    ↓
Extracted Text
```

## 2. Chunking

``` text
Extracted Text
    ↓
500-character chunks
    ↓
100-character overlap
```

## 3. Embeddings

``` text
Text Chunks
    ↓
Sentence Transformers
    ↓
Vector Embeddings
```

## 4. Vector Storage

``` text
Embeddings
    ↓
FAISS
    ↓
salary.index
```

Metadata is stored separately:

``` text
metadata.json
```

## 5. Query Processing

For a question such as:

``` text
What was my April salary?
```

the query metadata layer extracts:

``` json
{
    "month": "April",
    "year": 2026
}
```

## 6. Retrieval

``` text
Question
    ↓
Question Embedding
    ↓
FAISS Search
    ↓
Month/Year Filtering
    ↓
Relevant Chunks
```

The application retrieves multiple candidates and uses the relevant
salary chunks as LLM context.

## 7. Generation

``` text
Question
    +
Retrieved Salary Context
    ↓
Ollama / Llama 3.2
    ↓
Final Answer
```

------------------------------------------------------------------------

# 🗂️ Metadata

Each retrieved chunk contains metadata similar to:

``` json
{
    "source": "April_2026.pdf",
    "month": "April",
    "year": 2026
}
```

This allows questions to be narrowed to a specific salary period.

For example:

``` text
What was my April salary?
```

becomes:

``` text
month = April
year = 2026
```

before retrieval.

------------------------------------------------------------------------

# 💾 Persistent FAISS Storage

The vector store uses:

``` text
data/vector_store/
├── salary.index
└── metadata.json
```

`salary.index` stores the FAISS vector index.

`metadata.json` stores the corresponding text chunks and document
metadata.

This allows the application to persist the RAG data locally.

------------------------------------------------------------------------

# 🛡️ Hallucination Prevention

Salary information is sensitive, so the LLM prompt instructs the model
to:

-   Answer only from the retrieved salary context
-   Use exact salary amounts found in the context
-   Never invent salary values
-   Never guess missing information
-   Return a not-found response when information is unavailable
-   Treat "salary" as Net Pay when the user does not specify another
    salary component

Example:

``` text
Question:
What was my December 2025 salary?
```

If the relevant information is unavailable:

``` text
I couldn't find that information in your salary documents.
```

------------------------------------------------------------------------

# 🔐 Security

Salary payslips contain personal financial information.

Do **not** commit the following to GitHub:

``` text
data/documents/
data/vector_store/
venv/
.env
__pycache__/
*.pyc
```

The repository should contain only the application source code and
non-sensitive configuration.

------------------------------------------------------------------------

# 🧠 Why FAISS + metadata.json?

This project intentionally uses local file-based vector storage instead
of SQLite or PostgreSQL.

``` text
FAISS
  ↓
Vector similarity search

metadata.json
  ↓
Text + source + month + year
```

This keeps the project lightweight and focused on learning the RAG
architecture.

A relational database is not required for the current personal salary
use case.

------------------------------------------------------------------------

# 🌐 FastAPI vs Flask

The project demonstrates the same RAG backend exposed through two Python
web frameworks.

### FastAPI

Best for:

-   REST APIs
-   Automatic OpenAPI documentation
-   Pydantic validation
-   Modern API development
-   Async support

Run:

``` bash
python -m uvicorn app.fastapi_app:app --reload
```

### Flask

Best for:

-   Lightweight web applications
-   Simple REST APIs
-   Server-rendered HTML
-   Learning traditional Python web development

Run:

``` bash
python -m app.flask_app
```

The Flask version also provides the chatbot frontend.

Both implementations reuse:

``` text
app/services/
```

so the RAG logic is not duplicated.

------------------------------------------------------------------------

# 📈 Future Improvements

Possible future enhancements:

-   [ ] Conversation history
-   [ ] Streaming LLM responses
-   [ ] Better PDF/table extraction
-   [ ] Automatic salary field extraction
-   [ ] Salary comparison between months
-   [ ] Salary trend analysis
-   [ ] Better document deduplication
-   [ ] Incremental FAISS indexing
-   [ ] User authentication
-   [ ] User-specific salary documents
-   [ ] Docker deployment
-   [ ] Cloud deployment

------------------------------------------------------------------------

# 🎯 Project Goal

The goal is to build a personal AI salary assistant that can retrieve
information from multiple payslips and answer salary-related questions
using RAG.

Instead of manually opening:

``` text
January PDF
February PDF
March PDF
April PDF
May PDF
June PDF
July PDF
```

the user can ask:

``` text
What was my April salary?
```

and receive an answer based on the relevant salary document.

------------------------------------------------------------------------

# 👨‍💻 Author

**Sankar K**

Python Backend Developer

### Core Technologies

``` text
Python
FastAPI
Flask
RAG
FAISS
Sentence Transformers
Ollama
PyMuPDF
HTML
CSS
JavaScript
```

------------------------------------------------------------------------

## 📄 License

This project is intended for personal learning and portfolio purposes.
