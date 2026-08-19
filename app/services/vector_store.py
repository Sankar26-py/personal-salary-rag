import faiss #type: ignore
import numpy as np #type: ignore


class VectorStore:

    def __init__(self, dimension: int):
        self.index = faiss.IndexFlatL2(dimension) # Initialize a FAISS index for L2 distance 
        #with the specified dimension

    def add_embeddings(self, embeddings):
        embeddings = np.asarray(embeddings,dtype="float32") # Convert the embeddings to a NumPy 
                                                                    
        self.index.add(embeddings)

    def search(self, query_embedding, top_k=3):
        query_embedding = np.asarray(query_embedding,dtype="float32") # Convert the query embedding to a NumPy 
                                                                    #array of type float32
        distances, indices = self.index.search(query_embedding,top_k) 
        return distances, indices