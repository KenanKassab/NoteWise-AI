import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Paths
    DOCUMENTS_PATH = "data/documents/"
    VECTOR_DB_PATH = "data/vector_db/"
    
    # Embedding model
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"
    
    # LLM settings
    LLM_MODEL = "gpt-3.5-turbo"  # or "ollama/llama3" for local
    API_KEY = os.getenv("OPENAI_API_KEY")  # or OLLAMA_HOST
    
    # n8n webhook
    N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "http://localhost:5000/webhook")