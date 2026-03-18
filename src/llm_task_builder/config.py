from pathlib import Path
import os

BASE_DIR = Path.cwd()
DEFAULT_OUTPUT_DIR = BASE_DIR / "output"
STORAGE_DIR = BASE_DIR / "storage" / "tasks"

DEFAULT_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
STORAGE_DIR.mkdir(parents=True, exist_ok=True)

RAG_STORE_PATH = STORAGE_DIR / "rag_store.json"
GENERATION_HISTORY_PATH = STORAGE_DIR / "generation_history.jsonl"
EVENT_LOG_PATH = STORAGE_DIR / "events.jsonl"

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "deepseek/deepseek-chat")

MAX_RETRIES = 3
REQUEST_TIMEOUT_SECONDS = 90

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"