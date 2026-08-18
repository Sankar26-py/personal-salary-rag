from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import create_chunks
from app.services.embedding_service import create_embeddings
from app.services.vector_store import VectorStore


PDF_PATH = "data/documents/April_2026.pdf"


# 1. Extract PDF text
text = extract_text_from_pdf(PDF_PATH)

print("\nTEXT LENGTH:")
print(len(text))


# 2. Create chunks
chunks = create_chunks(text)

print("\nNUMBER OF CHUNKS:")
print(len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n--- CHUNK {i} ---")
    print(chunk)


# 3. Create embeddings
embeddings = create_embeddings(chunks)

print("\nEMBEDDING SHAPE:")
print(embeddings.shape)


# 4. Create FAISS index
dimension = embeddings.shape[1]

vector_store = VectorStore(dimension)

vector_store.add_embeddings(embeddings)

print("\nFAISS INDEX SIZE:")
print(vector_store.index.ntotal)


# 5. Search
question = "What was my salary in April 2026?"

query_embedding = create_embeddings([question])
distances, indices = vector_store.search(query_embedding,top_k=3)


# 6. Show retrieved chunks
print("\nRETRIEVED CHUNKS:")

for index in indices[0]:
    print("\n----------------")
    print(chunks[index])