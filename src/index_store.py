from __future__ import annotations

import json
from dataclasses import dataclass

import numpy as np

from src.chunking import NoteChunk, chunk_all_notes, chunk_to_dict
from src.config import CHUNKS_PATH, EMBEDDINGS_PATH, EMBED_BATCH_SIZE, INDEX_DIR, MANIFEST_PATH


@dataclass
class IndexData:
    chunks: list[NoteChunk]
    embeddings: np.ndarray
    manifest: dict


def _normalize(matrix: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return matrix / norms


def save_index(chunks: list[NoteChunk], embeddings: np.ndarray, manifest: dict) -> None:
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    CHUNKS_PATH.write_text(
        json.dumps([chunk_to_dict(chunk) for chunk in chunks], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    np.save(EMBEDDINGS_PATH, embeddings.astype(np.float32))
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def load_index() -> IndexData:
    chunks_raw = json.loads(CHUNKS_PATH.read_text(encoding="utf-8"))
    chunks = [NoteChunk(**item) for item in chunks_raw]
    embeddings = np.load(EMBEDDINGS_PATH)
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return IndexData(chunks=chunks, embeddings=embeddings, manifest=manifest)


def index_exists() -> bool:
    return CHUNKS_PATH.exists() and EMBEDDINGS_PATH.exists() and MANIFEST_PATH.exists()


def build_chunks() -> list[NoteChunk]:
    return chunk_all_notes()


def normalize_embeddings(embeddings: np.ndarray) -> np.ndarray:
    return _normalize(embeddings)


def iter_batches(items: list[str], batch_size: int = EMBED_BATCH_SIZE) -> list[list[str]]:
    return [items[i : i + batch_size] for i in range(0, len(items), batch_size)]
