from __future__ import annotations

import os
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
NOTES_DIR = ROOT_DIR / "ESADE_md"
DATA_DIR = ROOT_DIR / "data"
INDEX_DIR = DATA_DIR / "index"
CHUNKS_PATH = INDEX_DIR / "chunks.json"
EMBEDDINGS_PATH = INDEX_DIR / "embeddings.npy"
MANIFEST_PATH = INDEX_DIR / "manifest.json"
USAGE_DB_PATH = DATA_DIR / "usage.sqlite3"

SUBJECT_PARENT_FOLDER = "1.1"

EMBED_MODEL = os.getenv("EMBED_MODEL", "text-embedding-3-small")
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "anthropic")
CHAT_MODEL = os.getenv("CHAT_MODEL", "claude-3-5-haiku-20241022")
CHAT_MAX_TOKENS = int(os.getenv("CHAT_MAX_TOKENS", "700"))

CHUNK_SIZE_TOKENS = int(os.getenv("CHUNK_SIZE_TOKENS", "450"))
CHUNK_OVERLAP_TOKENS = int(os.getenv("CHUNK_OVERLAP_TOKENS", "100"))
MIN_WORDS_PER_CHUNK = int(os.getenv("MIN_WORDS_PER_CHUNK", "35"))

TOP_K = int(os.getenv("TOP_K", "6"))
MIN_SIMILARITY = float(os.getenv("MIN_SIMILARITY", "0.38"))
EMBED_BATCH_SIZE = int(os.getenv("EMBED_BATCH_SIZE", "64"))

APP_TITLE = os.getenv("APP_TITLE", "NOTES.ai")
APP_TAGLINE = os.getenv(
    "APP_TAGLINE",
    "A clean AI workspace for asking questions across my school notes, with grounded answers and visible sources.",
)

ACCESS_CODE = os.getenv("APP_ACCESS_CODE", "")
SESSION_QUERY_LIMIT = int(os.getenv("SESSION_QUERY_LIMIT", "3"))
DAILY_QUERY_LIMIT = int(os.getenv("DAILY_QUERY_LIMIT", "30"))
QUERY_COOLDOWN_SECONDS = int(os.getenv("QUERY_COOLDOWN_SECONDS", "10"))
