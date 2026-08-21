from pathlib import Path

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import create_chunks
from app.services.embedding_service import create_embeddings
from app.services.vector_store import VectorStore
from app.services.metadata_service import extract_salary_metadata
from app.services.llm_service import generate_answer


DOCUMENT_DIR = Path("data/documents")


class SalaryRAG:

    def __init__(self):
        self.vector_store = None
        self.initialize_vector_store()

    # def initialize_vector_store(self):

    #     documents = list(DOCUMENT_DIR.glob("*.pdf"))

    #     if not documents:
    #         print("No salary documents found.")
    #         return

    #     all_chunks = []
    #     all_metadata = []

    #     for pdf_path in documents:

    #         print(f"Processing: {pdf_path.name}")

    #         text = extract_text_from_pdf(str(pdf_path))
    #         chunks = create_chunks(text)
    #         salary_metadata = extract_salary_metadata(pdf_path.name,text)

    #         for chunk in chunks:
    #             all_chunks.append(chunk)
    #             all_metadata.append(
    #                 {
    #                     "text": chunk,
    #                     "source": pdf_path.name,
    #                     "month": salary_metadata["month"],
    #                     "year": salary_metadata["year"]
    #                 }
    #             )

    #     embeddings = create_embeddings(all_chunks)

    #     dimension = embeddings.shape[1]
    #     self.vector_store = VectorStore(dimension)
    #     #self.vector_store.reset(dimension)
    #     #self.vector_store.add_embeddings(embeddings, all_metadata)

    #     # Only add documents if the indX empty
    #     if self.vector_store.index.ntotal == 0:
    #         self.vector_store.add_embeddings(embeddings,all_metadata)
    #     print(f"Loaded {self.vector_store.index.ntotal} chunks.")

    def initialize_vector_store(self):

        documents = list(DOCUMENT_DIR.glob("*.pdf"))
        if not documents:
            print("No salary documents found.")
            return

        all_chunks = []
        all_metadata = []
        for pdf_path in documents:

            print(f"Processing: {pdf_path.name}")
            text = extract_text_from_pdf(str(pdf_path))
            chunks = create_chunks(text)
            salary_metadata = extract_salary_metadata(pdf_path.name,text)

            for chunk in chunks:
                all_chunks.append(chunk)
                all_metadata.append(
                    {
                        "text": chunk,
                        "source": pdf_path.name,
                        "month": salary_metadata["month"],
                        "year": salary_metadata["year"]
                    }
                )

        if not all_chunks:
            print("No text found in salary documents.")
            return

        embeddings = create_embeddings(all_chunks)
        dimension = embeddings.shape[1]

        # Create a completely fresh vector store
        self.vector_store = VectorStore(dimension)
        # Clear old FAISS data
        self.vector_store.reset(dimension)
        # Add ALL current documents
        self.vector_store.add_embeddings(embeddings,all_metadata)

        print(f"Indexed {len(documents)} documents")
        print(f"Indexed {len(all_chunks)} chunks")

    # def ask(self,question: str,month: str | None = None,year: int | None = None):

    #     if self.vector_store is None:
    #         return {
    #             "answer": "No salary documents are available.",
    #             "sources": []
    #         }

    #     query_embedding = create_embeddings([question])

    #     distances, indices = self.vector_store.search(query_embedding,top_k=10)

    #     retrieved_chunks = []
    #     sources = []

    #     for index in indices:
    #         metadata = self.vector_store.metadata[index]

    #         # Metadata filtering
    #         if month:
    #             if metadata["month"] != month:
    #                 continue
    #         if year:
    #             if metadata["year"] != year:
    #                 continue

    #         retrieved_chunks.append(metadata["text"])

    #         sources.append(
    #             {
    #                 "source": metadata["source"],
    #                 "month": metadata["month"],
    #                 "year": metadata["year"]
    #             }
    #         )

    #     if not retrieved_chunks:

    #         return {
    #             "answer": (
    #                 "I couldn't find that information "
    #                 "in your salary documents."
    #             ),
    #             "sources": []
    #         }

    #     context = "\n\n".join(retrieved_chunks)

    #     answer = generate_answer(question,context)

    #     return {
    #         "question": question,
    #         "answer": answer,
    #         "sources": sources
    #     }

    def retrieve(self,question: str,month: str | None = None,year: int | None = None):

        if not self.vector_store:
            return []

        # Createquestion embedding
        query_embedding = create_embeddings([question])
        # Retrieve many candidates
        distances, indices = (self.vector_store.search(query_embedding,top_k=50))

        candidates = []
        for position, index in enumerate(indices):

            metadata = (self.vector_store.metadata[index])
            # Metadata filtering
            if month:
                if metadata["month"] != month:
                    continue
            if year:
                if metadata["year"] != year:
                    continue
            candidates.append(
                {
                    "metadata": metadata,
                    "distance": float(
                        distances[position]
                    )
                }
            )

        # If month/year specified, use all matching chunks
        if month or year:
            # Sort by FAISS similarity
            candidates.sort(key=lambda item: item["distance"])
        else:
            candidates.sort(key=lambda item: item["distance"])
        # Keep top relevant chunks
        candidates = candidates[:8]
        results = []
        for item in candidates:
            metadata = item["metadata"]
            # print("\n================ RETRIEVED CHUNK ================")
            # print("Source:",metadata["source"])
            # print("Month:",metadata["month"])
            # print("Year:",metadata["year"])
            # print("Distance:",item["distance"])
            # print("Text:")
            # print(metadata["text"])
            # print("===================================================\n")

            results.append(metadata)
        return results