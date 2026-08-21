import json
from pathlib import Path

import faiss #type: ignore
import numpy as np #type: ignore


class VectorStore:

    def __init__(self,dimension: int,
                 index_path: str = "data/vector_store/salary.index",
                 metadata_path: str = "data/vector_store/metadata.json"):

        self.index_path = Path(index_path)
        self.metadata_path = Path(metadata_path)
        self.index_path.parent.mkdir(parents=True,exist_ok=True)
        self.metadata = []

        # Load existing index
        if self.index_path.exists():
            self.index = faiss.read_index(str(self.index_path))
            if self.metadata_path.exists():
                with self.metadata_path.open("r",encoding="utf-8") as file:
                    self.metadata = json.load(file)
        else:
            self.index = faiss.IndexFlatL2(dimension)

    def add_embeddings(self,embeddings,metadata):

        embeddings = np.asarray(embeddings,dtype="float32") # Convert the query embedding to a NumPy 
                                                                    #array of type float32
        self.index.add(embeddings)
        self.metadata.extend(metadata)
        self.save()

    def search(self,query_embedding,top_k=3):

        query_embedding = np.asarray(query_embedding,dtype="float32") # Convert the query embedding to a NumPy 
                                                                    #array of type float32
        if self.index.ntotal == 0:
            return [], []
        top_k = min(top_k,self.index.ntotal)
        distances, indices = self.index.search(query_embedding,top_k)
        return distances[0], indices[0]

    def save(self):
        faiss.write_index(self.index,str(self.index_path))
        with self.metadata_path.open("w",encoding="utf-8") as file:
            json.dump(self.metadata,file,indent=4,ensure_ascii=False)

    def reset(self, dimension: int):
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []
        self.save()

   