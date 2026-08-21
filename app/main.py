from pathlib import Path
import shutil

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from app.services.pdf_service import extract_text_from_pdf
from app.services.rag_service import SalaryRAG
from app.services.query_service import extract_query_metadata

app = FastAPI(title="Personal Salary RAG",
              description="RAG chatbot for personal salary documents",version="1.0.0")

DOCUMENT_DIR = Path("data/documents")
DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/health")
def health_check():
    total_chunks = 0
    if rag.vector_store:
        total_chunks = (rag.vector_store.index.ntotal)

    return {
        "status": "healthy",
        "service": "Personal Salary RAG",
        "indexed_chunks": total_chunks
    }

@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400,detail="Only PDF files are supported")
    file_path = DOCUMENT_DIR / file.filename

    with file_path.open("wb") as g:
        shutil.copyfileobj(file.file,g)

    extracted_text = extract_text_from_pdf(str(file_path))

    # rebuild rag index
    global rag
    rag = SalaryRAG()

    return {
        "filename": file.filename,
        "message": "PDF uploaded and indexed successfully",
        "text_length": len(extracted_text)
    }

rag = SalaryRAG()

class ChatRequest(BaseModel):
    question: str
    month: str | None = None
    year: int | None = None

@app.post("/chat")
async def chat(request: ChatRequest):
    query_metadata = extract_query_metadata(request.question)
    result = rag.ask(
        question=request.question,
        month=query_metadata["month"],
        year=query_metadata["year"]
    )

    return result

# @app.post("/documents/reindex")
# async def reindex_documents():
#     global rag
#     rag = SalaryRAG()
#     return {"message": "All salary documents reindexed successfully"}