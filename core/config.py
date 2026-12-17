"""
Any values defines here automatically overrides form .env file 
"""
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    API_KEY:str=""
    EMBEDDINGS_MODEL:str="sentence-transformers/all-MiniLM-L6-v2"
    LLM_MODEL:str="gemini-3.5-flash-lite"
    CHUNK_SIZE:int=600
    CHUNK_OVERLAP:int=100
    TOP_K:int=4

    VECTOR_DB:str="chromadb"
    CHROMA_PERSISTENT_DIRECTORY:str="./storage/chromadb"

    model_config=SettingsConfigDict(env_file=".env", extra="ignore")


settings=Settings()
