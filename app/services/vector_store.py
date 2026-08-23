import json
from pathlib import Path

import faiss #type: ignore
import numpy as np #type: ignore

VECTOR_DIR = Path("data/vector_store")
INDEX_PATH = (VECTOR_DIR / "salary.index")
METADATA_PATH = (VECTOR_DIR / "metadata.json")

class VectorStore:

    def __init__(self,dimension: int):

        VECTOR_DIR.mkdir(parents=True,exist_ok=True)

        self.dimension = dimension
        self.index = (faiss.IndexFlatL2(dimension))
        self.metadata = []
        self.load()

        # self.dimension = Path(index_path)
        # self.metadata_path = Path(metadata_path)
        # self.index_path.parent.mkdir(parents=True,exist_ok=True)
        # self.metadata = []

        # # Load existing index
        # if self.index_path.exists():
        #     self.index = faiss.read_index(str(self.index_path))
        #     if self.metadata_path.exists():
        #         with self.metadata_path.open("r",encoding="utf-8") as file:
        #             self.metadata = json.load(file)
        # else:
        #     self.index = faiss.IndexFlatL2(dimension)

    def add_embeddings(self,embeddings,metadata):

        embeddings = np.asarray(embeddings,dtype="float32") # Convert the query embedding to a NumPy 
                                                                    #array of type float32
        self.index.add(embeddings)
        self.metadata.extend(metadata)
        self.save()

    def search(self,query_embedding,top_k:int = 5):

        # query_embedding = np.asarray(query_embedding,dtype="float32") # Convert the query embedding to a NumPy 
        #                                                             #array of type float32
        if self.index.ntotal == 0:
            return np.array([]),np.array([])
        
        # top_k = min(top_k,self.index.ntotal)
        # distances, indices = self.index.search(query_embedding,top_k)
        # return distances[0], indices[0]

        query_embedding = np.asarray(query_embedding,dtype="float32")
        top_k = min(top_k,self.index.ntotal)
        distances, indices = (self.index.search(query_embedding,top_k))
        return (distances[0],indices[0])

    def save(self):
        faiss.write_index(self.index,str(INDEX_PATH))
        with METADATA_PATH.open("w",encoding="utf-8") as file:
            json.dump(self.metadata,file,indent=2,ensure_ascii=False)

    def load(self):

        if (INDEX_PATH.exists() and METADATA_PATH.exists()):
            try:
                self.index = (faiss.read_index(str(INDEX_PATH)))
                with METADATA_PATH.open("r",encoding="utf-8") as file:
                    self.metadata = (json.load(file))
                print(f"Loaded {self.index.ntotal} ""vectors from FAISS.")

            except Exception as error:
                print("Could not load "f"existing vector store: {error}")

    def reset(self, dimension: int):
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []
        self.save()

   