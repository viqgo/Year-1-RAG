from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from dotenv import load_dotenv

from src.chunking import iter_markdown_files
from src.config import EMBED_BATCH_SIZE, NOTES_DIR
from src.index_store import build_chunks, normalize_embeddings, save_index
from src.llm import embed_texts


load_dotenv()


def corpus_digest() -> str:
    sha = hashlib.sha256()
    for path in iter_markdown_files():
        sha.update(str(path.relative_to(NOTES_DIR)).encode("utf-8"))
        sha.update(path.read_bytes())
    return sha.hexdigest()


def main() -> None:
    if not NOTES_DIR.exists():
        sys.exit(f"Notes folder not found: {NOTES_DIR}")

    chunks = build_chunks()
    if not chunks:
        sys.exit("No chunks were produced from the markdown notes.")

    print(f"Chunked {len(chunks)} note passages. Embedding with OpenAI...")
    embeddings: list[list[float]] = []
    for start in range(0, len(chunks), EMBED_BATCH_SIZE):
        batch = chunks[start : start + EMBED_BATCH_SIZE]
        embeddings.extend(embed_texts([chunk.text for chunk in batch]))
        print(f"Embedded {start + len(batch)}/{len(chunks)}")

    matrix = normalize_embeddings(np.array(embeddings, dtype=np.float32))
    manifest = {
        "chunk_count": len(chunks),
        "embedding_dimensions": int(matrix.shape[1]),
        "corpus_digest": corpus_digest(),
    }
    save_index(chunks=chunks, embeddings=matrix, manifest=manifest)
    print(json.dumps(manifest, indent=2))
    print("Saved local index in data/index/")


if __name__ == "__main__":
    main()
