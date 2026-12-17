from core.config import settings
from rag.embeddings import get_embeddings
from rag.vectorstore.chroma_store import build_chroma

class Retriever:

    def __init__(self):
        self.store=build_chroma(get_embeddings())
    def retriever(self,question:str):
        return self.store.similarity_search(question, settings.TOP_K)

retriever = Retriever()

    