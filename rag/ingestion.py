from rag.chunker import spilte_docs
from rag.loader import load_document
from rag.embeddings import get_embeddings
from rag.vectorstore.chroma_store import build_chroma


def ingest_directory(directory="data/documents"):
    docs = load_document(directory)
    if not docs:
        raise ValueError(f" No support document found in {directory}")

    chunks=spilte_docs(docs)
    embeddings = get_embeddings()

    # reset the old collection, then add every current chunk exactly once.
    store = build_chroma(embeddings=embeddings, documents=chunks, reset=True)
    return {"Docs":len(docs), "chunks":len(chunks), "vector_store":store.__class__.__name__}

if __name__ == "__main__":
    result = ingest_directory()
    print("Ingestion Complted : ", result)