from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import shutil

from app.services.pdf_service import extract_text_from_pdf

from pydantic import BaseModel
from app.services.rag_service import SalaryRAG

app = FastAPI(title="Personal Salary RAG",
              description="RAG chatbot for personal salary documents",version="1.0.0")

DOCUMENT_DIR = Path("data/documents")
DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/health")
def health_check():
    return {"status": "healthy","message": "Personal Salary RAG API is running"}

@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400,detail="Only PDF files are supported")

    file_path = DOCUMENT_DIR / file.filename

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text_from_pdf(str(file_path))

    return {
        "filename": file.filename,
        "message": "PDF uploaded successfully",
        "text_length": len(extracted_text),
        "text": extracted_text
    }

rag = SalaryRAG()

class ChatRequest(BaseModel):
    question: str
    month: str | None = None
    year: int | None = None

@app.post("/chat")
async def chat(request: ChatRequest):

    result = rag.ask(
        question = request.question,
        month=request.month,
        year=request.year
        )

    return result

@app.post("/documents/reindex")
async def reindex_documents():
    global rag
    rag = SalaryRAG()
    return {"message": "All salary documents reindexed successfully"}