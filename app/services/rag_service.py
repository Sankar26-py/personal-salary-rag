from pathlib import Path

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import create_chunks
from app.services.embedding_service import create_embeddings
from app.services.vector_store import VectorStore
from app.services.metadata_service import extract_salary_metadata

DOCUMENT_DIR = Path("data/documents")

class SalaryRAG:

    def __init__(self):
        self.vector_store = None
        self.initialize_vector_store()

    def initialize_vector_store(self):
        documents = list(DOCUMENT_DIR.glob("*.pdf"))
        if not documents:
            print("No salary documents found.")
            return

        all_chunks = []
        all_metadata = []

        for pdf_path in documents:

            print(f"Processing: "f"{pdf_path.name}")
            text = (extract_text_from_pdf(str(pdf_path)))
            chunks = create_chunks(text)
            salary_metadata = (extract_salary_metadata(pdf_path.name,text))

            for chunk in chunks:
                all_chunks.append(chunk)
                all_metadata.append(
                    {
                    "text": chunk,
                    "source": (pdf_path.name),
                    "month": (salary_metadata["month"]),
                    "year": (salary_metadata["year"])
                    }
                )

        if not all_chunks:
            print("No text chunks found.")
            return

        # Create embeddings
        embeddings = (create_embeddings(all_chunks))
        dimension = (embeddings.shape[1])

        # Create fresh vector stor
        self.vector_store = (VectorStore(dimension))
        self.vector_store.reset(dimension)

        # Store embeddings
        self.vector_store.add_embeddings(embeddings,all_metadata)

        print(f"Indexed {len(documents)} documents")
        print(f"Indexed {len(all_chunks)} chunks")

    # RETRIEVE
    def retrieve(self,question: str,month: str | None = None,year: int | None = None):

        if not self.vector_store:
            return []

        query_embedding = (create_embeddings([question]))

        # Retrieve many candidates
        distances, indices = (self.vector_store.search(query_embedding,top_k=50))
        candidates = []

        # Metadata filtering

        for position, index in enumerate(indices):

            if index < 0:
                continue

            metadata = (
                self.vector_store.metadata[int(index)])

            if month:
                if metadata["month"] != month:
                    continue

            if year:
                if metadata["year"] != year:
                    continue

            candidates.append(
                {
                    "metadata": metadata,
                    "distance": float(distances[position])
                }
            )
    
        # Rank
        candidates.sort(key=lambda item:item["distance"])

        # Return top chunks

        candidates = candidates[:8]
        results = []
        for item in candidates:
            metadata = item["metadata"]
            print("\n================ RETRIEVED CHUNK ================")
            print("Source:",metadata["source"])
            print("Month:",metadata["month"])
            print("Year:",metadata["year"])
            print("Distance:",item["distance"])
            print("Text:")
            print(metadata["text"])
            print("==========================================")

            results.append(metadata)
        return results

    # GET DOCUMENT CHUNKS

    def get_document_chunks(self,month: str,year: int):

        if not self.vector_store:
            return []

        results = []
        for metadata in (self.vector_store.metadata):
            if ( metadata["month"] == month and metadata["year"] == year):
                results.append(metadata)

        return results