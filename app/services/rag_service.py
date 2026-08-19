from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import create_chunks
from app.services.embedding_service import create_embeddings
from app.services.vector_store import VectorStore
from app.services.llm_service import generate_answer
from pathlib import Path

#DOCUMENT_DIR = Path("data/documents")
PDF_PATH = "data/documents/April_2026.pdf"


class SalaryRAG:

    def __init__(self):

        # Extract PDF text
        text = extract_text_from_pdf(PDF_PATH)
        # Create chunks
        self.chunks = create_chunks(text)
        # Create embeddings
        embeddings = create_embeddings(self.chunks)
        # Create FAISS index
        dimension = embeddings.shape[1]

        self.vector_store = VectorStore(dimension)
        self.vector_store.add_embeddings(embeddings)

    def ask(self, question: str):

        # Convert question into embedding
        query_embedding = create_embeddings([question])
        # Retrieve relevant chunks
        distances, indices = self.vector_store.search(query_embedding,top_k=3)

        retrieved_chunks = []
        for index in indices[0]:
            retrieved_chunks.append(self.chunks[index])
        context = "\n\n".join(retrieved_chunks)

        # Generate ans
        answer = generate_answer(question,context)

        return {
            "question": question,
            "answer": answer,
            "sources": retrieved_chunks
        }