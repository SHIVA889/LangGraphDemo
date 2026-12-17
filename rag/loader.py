from langchain_community.document_loaders import PyPDFLoader, TextLoader
from pathlib import Path

supported={".md",".txt", ".pdf"}
def load_document(directoory:str):
    docs=[]
    for path in Path(directoory).glob("*"):
        if not path.is_file() or path.suffix.lower() not in supported:
            continue
        loader = PyPDFLoader(str(path)) if path.suffix.lower() == ".pdf" else TextLoader(str(path), encoding="utf-8")
        loaded = loader.load()
        for doc in loaded:
            doc.metadata["source"] = path.name

        docs.extend(loaded)
    return docs

