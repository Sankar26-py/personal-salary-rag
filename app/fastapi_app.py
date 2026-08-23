from pathlib import Path
import shutil

from fastapi import FastAPI,UploadFile,File,HTTPException
from pydantic import BaseModel

from app.services.pdf_service import extract_text_from_pdf
from app.services.rag_service import SalaryRAG
from app.services.query_service import extract_query_metadata
from app.services.llm_service import generate_answer

app = FastAPI(title="Personal Salary RAG",description=(
        "Personal salary chatbot using "
        "FAISS, metadata.json and Ollama"),version="1.0.0")


DOCUMENT_DIR = Path("data/documents")
DOCUMENT_DIR.mkdir(parents=True,exist_ok=True)

rag = SalaryRAG()

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():

    return {"application": ("Personal Salary RAG"),
        "framework": "FastAPI",
        "status": "running"
    }

@app.get("/health")
def health():
    indexed_chunks = 0
    if rag.vector_store:
        indexed_chunks = (rag.vector_store.index.ntotal)

    return {
        "status": "healthy",
        "framework": "FastAPI",
        "indexed_chunks": indexed_chunks
    }

@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    global rag
    if not file.filename:
        raise HTTPException(status_code=400,detail="Filename is required")

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400,detail=("Only PDF files are supported"))

    file_path = (DOCUMENT_DIR/ file.filename)
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

    extracted_text = (extract_text_from_pdf(str(file_path)))

    if not extracted_text.strip():
        raise HTTPException(status_code=400,detail=("Could not extract text from PDF"))

    rag = SalaryRAG()
    return {
        "message": ("PDF uploaded and indexed successfully"),
        "filename": file.filename,
        "text_length": len(extracted_text),
        "indexed_chunks": (
            rag.vector_store.index.ntotal
            if rag.vector_store
            else 0
        )
    }


@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    question = request.question

    query_metadata = (extract_query_metadata(question))

    month = query_metadata["month"]
    year = query_metadata["year"]
    print("Query metadata:",query_metadata)

    retrieved_documents = (
        rag.retrieve(
            question=question,
            month=month,
            year=year
        )
    )

    context_parts = []

    for document in (retrieved_documents):
        context_parts.append(
            f"""
            SOURCE: {document["source"]}

            MONTH: {document["month"]}

            YEAR: {document["year"]}

            CONTENT:

            {document["text"]}
            """)
            
    context = "\n\n".join(context_parts)
    answer = generate_answer(question=question,context=context)

    sources = [
        {
            "source": document["source"],
            "month": document["month"],
            "year": document["year"]
        }
        for document in retrieved_documents
    ]

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }

@app.get("/debug/{month}/{year}")
def debug_document(month: str,year: int):
    chunks = (rag.get_document_chunks(month,year))
    return {
        "month": month,
        "year": year,
        "chunk_count": len(chunks),
        "chunks": chunks
    }