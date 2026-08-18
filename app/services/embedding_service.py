from sentence_transformers import SentenceTransformer #type: ignore


model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks: list[str]): # Create embeddings for a list of text chunks
    embeddings = model.encode(chunks,convert_to_numpy=True) 
    return embeddings