# 💰 Personal Salary RAG Chatbot

A personal **Retrieval-Augmented Generation (RAG)** chatbot built with **FastAPI** that allows users to upload salary documents and ask natural-language questions about their salary history.

The application extracts information from salary PDFs, creates embeddings, stores them in a persistent FAISS vector index, retrieves relevant salary information, and uses **Ollama** to generate answers based only on the retrieved document context.

---

## 🚀 Features

- 📄 Upload salary PDF documents
- 🔍 Extract text from PDF payslips
- ✂️ Split documents into smaller chunks
- 🧠 Generate embeddings using Sentence Transformers
- 📦 Store embeddings using FAISS
- 💾 Persist FAISS index and metadata locally
- 🗂️ Support multiple salary documents
- 📅 Detect salary month and year
- 🎯 Filter retrieval using month/year metadata
- 🤖 Generate answers using Ollama
- 🔗 Return source document information
- 🛡️ Prevent the LLM from inventing salary information
- ⚡ FastAPI REST APIs
- 🧪 Pytest-based testing
- 📚 Swagger/OpenAPI documentation

---

## 🏗️ Architecture

```text
                 Salary PDF
                     │
                     ▼
              ┌─────────────┐
              │   FastAPI   │
              │ PDF Upload  │
              └──────┬──────┘
                     │
                     ▼
              ┌─────────────┐
              │  PyMuPDF    │
              │Text Extract │
              └──────┬──────┘
                     │
                     ▼
              ┌─────────────┐
              │  Chunking   │
              └──────┬──────┘
                     │
                     ▼
          ┌─────────────────────┐
          │ Sentence Transformers│
          │     Embeddings      │
          └──────────┬──────────┘
                     │
                     ▼
              ┌─────────────┐
              │    FAISS    │
              │Vector Search│
              └──────┬──────┘
                     │
                     ▼
             Metadata Filtering
              Month / Year
                     │
                     ▼
              Relevant Context
                     │
                     ▼
              ┌─────────────┐
              │   Ollama    │
              │     LLM     │
              └──────┬──────┘
                     │
                     ▼
               Final Answer
````

---

## 🛠️ Tech Stack

| Technology            | Purpose                  |
| --------------------- | ------------------------ |
| Python                | Programming language     |
| FastAPI               | REST API framework       |
| PyMuPDF               | PDF text extraction      |
| Sentence Transformers | Text embeddings          |
| FAISS                 | Vector similarity search |
| Ollama                | Local LLM inference      |
| Pydantic              | Request validation       |
| Pytest                | Testing                  |
| Uvicorn               | ASGI server              |
| Git                   | Version control          |

---

## 📂 Project Structure

```text
personal-salary-rag/
│
├── app/
│   ├── __init__.py
│   ├── main.py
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
├── data/
│   ├── documents/
│   │
│   └── vector_store/
│
├── tests/
│   └── test_query_service.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/personal-salary-rag.git
```

```bash
cd personal-salary-rag
```

---

### 2. Create a virtual environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Ollama Setup

Install Ollama and pull the LLM model:

```bash
ollama pull llama3.2
```

Test the model:

```bash
ollama run llama3.2
```

Once the model responds, exit:

```text
/bye
```

The application uses Ollama to generate answers from the retrieved salary context.

---

## ▶️ Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 🔌 API Endpoints

## Health Check

### `GET /health`

Checks whether the application is running.

Example response:

```json
{
    "status": "healthy",
    "service": "Personal Salary RAG",
    "indexed_chunks": 10
}
```

---

## Upload Salary Document

### `POST /documents/upload`

Upload a salary PDF.

Example:

```text
April_2026.pdf
```

The application:

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
FAISS
 ↓
Metadata
```

Example response:

```json
{
    "filename": "April_2026.pdf",
    "message": "PDF uploaded and indexed successfully",
    "text_length": 1090
}
```

---

## Reindex Documents

### `POST /documents/reindex`

Rebuilds the vector index from the salary PDFs currently stored in:

```text
data/documents/
```

---

## Chat

### `POST /chat`

Ask a question about your salary documents.

Request:

```json
{
    "question": "What was my April 2026 salary?"
}
```

Example response:

```json
{
    "question": "What was my April 2026 salary?",
    "answer": "Your April 2026 net salary was ₹XX,XXX.",
    "sources": [
        {
            "source": "April_2026.pdf",
            "month": "April",
            "year": 2026
        }
    ]
}
```

---

# 💬 Example Questions

The chatbot can answer questions such as:

```text
What was my April 2026 salary?
```

```text
What was my basic salary in April?
```

```text
How much was deducted from my May salary?
```

```text
What was my salary in June?
```

```text
What was my variable pay in April?
```

```text
What was my net salary?
```

The goal is to allow natural-language questions instead of requiring users to manually specify document names.

---

# 🔍 RAG Pipeline

The application follows the standard RAG workflow.

### 1. Document ingestion

```text
Salary PDF
    ↓
PyMuPDF
    ↓
Extracted text
```

### 2. Chunking

```text
Extracted text
    ↓
Smaller text chunks
```

### 3. Embeddings

```text
Text chunks
    ↓
Sentence Transformer
    ↓
Numerical vectors
```

### 4. Vector storage

```text
Embeddings
    ↓
FAISS
    ↓
Persistent vector index
```

### 5. Retrieval

```text
User Question
    ↓
Question Embedding
    ↓
FAISS Similarity Search
    ↓
Relevant Salary Chunks
```

### 6. Generation

```text
Question
    +
Retrieved Context
    ↓
Ollama
    ↓
Final Answer
```

---

# 🗂️ Metadata

Each salary chunk contains metadata such as:

```json
{
    "source": "April_2026.pdf",
    "month": "April",
    "year": 2026
}
```

This allows the application to narrow retrieval to a specific salary period.

For example:

```text
"What was my April salary?"
```

can be interpreted as:

```text
month = April
year = 2026
```

before generating the final answer.

---

# 💾 Persistent Vector Store

The FAISS index is stored locally:

```text
data/
└── vector_store/
    ├── salary.index
    └── metadata.json
```

This allows the application to preserve the vector index between application restarts.

---

# 🛡️ Hallucination Prevention

Salary information is sensitive, so the LLM is instructed to:

* Answer only using retrieved context
* Never invent salary amounts
* Never guess missing information
* Return a not-found response when information is unavailable
* Provide the source document when possible

Example:

```text
Question:
What was my December 2025 salary?
```

If no relevant document exists:

```text
I couldn't find that information in your salary documents.
```

---

# 🔐 Security

Salary documents contain personal financial information.

The following files/directories should **never be committed to GitHub**:

```text
.env
data/documents/
data/vector_store/
venv/
__pycache__/
```

The actual salary PDFs are intentionally excluded from version control.

---

# 🧪 Testing

Run tests using:

```bash
pytest
```

Example tests cover:

* Month extraction
* Year extraction
* Query metadata detection
* RAG functionality

---

# 📌 Future Improvements

Possible future enhancements:

* [ ] PostgreSQL document metadata storage
* [ ] JWT authentication
* [ ] User-specific salary documents
* [ ] Better document deduplication
* [ ] Incremental FAISS indexing
* [ ] Salary comparison between months
* [ ] Salary trend analysis
* [ ] Automatic salary field extraction
* [ ] Frontend chatbot interface
* [ ] Docker deployment
* [ ] Cloud deployment
* [ ] Conversation history
* [ ] Streaming LLM responses
* [ ] Better PDF/table extraction

---

# 🎯 Project Goal

The goal of this project is to build a personal AI assistant that can securely retrieve information from salary documents and answer salary-related questions using **Retrieval-Augmented Generation**.

Instead of manually opening multiple payslips:

```text
April PDF
May PDF
June PDF
July PDF
...
```

the user can simply ask:

```text
"What was my April salary?"
```

and receive an answer based on the relevant salary document.

---

## 👨‍💻 Author

**Sankar K**

Python Backend Developer

### Core Technologies

```text
Python • FastAPI • Django • REST APIs • PostgreSQL
FAISS • RAG • Sentence Transformers • Ollama
```

---

## 📄 License

This project is intended for personal learning and portfolio purposes.

```

One small suggestion: **keep the README public, but keep your actual payslips and `metadata.json` private**. Your `.gitignore` setup is especially important for this project.
```
