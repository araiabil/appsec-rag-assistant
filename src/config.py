import os
from dotenv import load_dotenv

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
QDRANT_COLLECTION = os.getenv("QDRANT_COLLECTION", "appsec_kb")

EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
EMBED_DIM = 384  # output size of all-MiniLM-L6-v2

# Any OpenAI-compatible endpoint (Ollama, Groq, Gemini, OpenRouter, ...)
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "http://localhost:11434/v1")
LLM_API_KEY = os.getenv("LLM_API_KEY", "ollama")  # Ollama ignores the key
LLM_MODEL = os.getenv("LLM_MODEL", "llama3.2")

TOP_K = int(os.getenv("TOP_K", "4"))
DATA_PATH = os.getenv("DATA_PATH", "data/appsec_knowledge.json")
