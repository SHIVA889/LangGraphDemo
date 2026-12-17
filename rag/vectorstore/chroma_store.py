from langchain_chroma import Chroma
from core.config import settings

COLLECTION_NAME="policy_data"

def build_chroma(embeddings, documents=None, *, reset=False):
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=settings.CHROMA_PERSISTENT_DIRECTORY

    )

    if reset:
        vector_store.reset_collection()
        
    if documents:
        vector_store.add_documents(documents)

    return vector_store



