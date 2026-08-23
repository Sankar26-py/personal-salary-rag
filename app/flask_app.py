from pathlib import Path

from flask import Flask,request,jsonify,render_template #type: ignore

from app.services.pdf_service import extract_text_from_pdf
from app.services.rag_service import SalaryRAG
from app.services.query_service import extract_query_metadata
from app.services.llm_service import generate_answer,get_available_models


BASE_DIR = Path(__file__).resolve().parent.parent

app = Flask(__name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),static_url_path="/static")

DOCUMENT_DIR = Path("data/documents")
DOCUMENT_DIR.mkdir(parents=True,exist_ok=True)

rag = SalaryRAG()

@app.route("/")
def home():
    return render_template("chat.html")

@app.route("/health",methods=["GET"])
def health():
    indexed_chunks = 0
    if rag.vector_store:
        indexed_chunks = (rag.vector_store.index.ntotal)

    return jsonify({
        "status": "healthy",
        "framework": "Flask",
        "indexed_chunks": indexed_chunks
    })

@app.route("/documents/upload",methods=["POST"])
def upload_document():
    global rag
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]
    if not file.filename:
        return jsonify({"error": "Filename is required"}), 400

    if not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": ("Only PDF files are supported")}), 400

    file_path = (DOCUMENT_DIR/ file.filename)
    file.save(str(file_path))

    extracted_text = (extract_text_from_pdf(str(file_path)))

    if not extracted_text.strip():
        return jsonify({"error": ("Could not extract text from PDF")}), 400

    rag = SalaryRAG()
    return jsonify({
        "message": ("PDF uploaded and indexed successfully"),
        "filename": file.filename,
        "text_length": len(extracted_text),
        "indexed_chunks": (
            rag.vector_store.index.ntotal
            if rag.vector_store
            else 0
        )
    })

@app.route("/chat",methods=["POST"])
def chat_endpoint():

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": ("JSON request body is required")}), 400
    
    question = data.get("question")
    if not question:
        return jsonify({"error": "Question is required"}), 400

    model_key = data.get("model","qwen")

    if model_key not in get_available_models():
        return jsonify({
            "error": (f"Invalid model: {model_key}"),
            "available_models":list(get_available_models().keys())}), 400

    query_metadata = (extract_query_metadata(question))

    month = query_metadata["month"]
    year = query_metadata["year"]
    print( "Query metadata:",query_metadata)

    retrieved_documents = (
        rag.retrieve(
            question=question,
            month=month,
            year=year
        )
    )

    context_parts = []
    for document in retrieved_documents:
        text = document["text"][:2000]
        context_parts.append(
            f"""
            SOURCE: {document["source"]}
            MONTH: {document["month"]}
            YEAR: {document["year"]}
            CONTENT:{text}""")

    context = "\n\n".join(context_parts)

    answer = generate_answer(
        question=question,
        context=context,
        model_key=model_key
    )

    sources = [
        {
            "source": document["source"],
            "month": document["month"],
            "year": document["year"]
        }
        for document in retrieved_documents
    ]

    return jsonify({
        "question": question,
        "model": (get_available_models()[model_key]),
        "answer": answer,
        "sources": sources
    })

@app.route("/debug/<month>/<int:year>",methods=["GET"])
def debug_document(month,year):

    chunks = (
        rag.get_document_chunks(
            month,
            year
        )
    )

    return jsonify({
        "month": month,
        "year": year,
        "chunk_count": len(chunks),
        "chunks": chunks
    })

@app.route("/models",methods=["GET"])
def models():
    return jsonify({"models": get_available_models()})

if __name__ == "__main__":
    app.run(host="127.0.0.1",port=8000,debug=True)