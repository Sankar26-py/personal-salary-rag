from sentence_transformers import SentenceTransformer #type: ignore

MODEL_NAME = ("sentence-transformers/""all-MiniLM-L6-v2")

_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model

def create_embeddings(texts: list[str]): # Create embeddings for a list of text chunks
    model = get_model()
    embeddings = model.encode(texts,convert_to_numpy=True,normalize_embeddings=True) 
    return embeddings