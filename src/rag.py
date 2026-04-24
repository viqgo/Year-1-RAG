from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from src.chunking import NoteChunk
from src.config import MIN_SIMILARITY, TOP_K
from src.index_store import IndexData
from src.llm import embed_texts


@dataclass
class SearchHit:
    chunk: NoteChunk
    similarity: float


def list_subjects(index: IndexData) -> list[str]:
    return sorted({chunk.subject for chunk in index.chunks})


def retrieve(
    query: str,
    index: IndexData,
    subject: str | None = None,
    top_k: int = TOP_K,
    min_similarity: float = MIN_SIMILARITY,
) -> list[SearchHit]:
    query_embedding = np.array(embed_texts([query])[0], dtype=np.float32)
    query_embedding /= max(np.linalg.norm(query_embedding), 1e-12)

    similarities = index.embeddings @ query_embedding
    order = np.argsort(similarities)[::-1]

    hits: list[SearchHit] = []
    for idx in order:
        chunk = index.chunks[int(idx)]
        similarity = float(similarities[int(idx)])
        if subject and chunk.subject != subject:
            continue
        if similarity < min_similarity:
            continue
        hits.append(SearchHit(chunk=chunk, similarity=similarity))
        if len(hits) >= top_k:
            break
    return hits


def context_blocks(hits: list[SearchHit]) -> list[str]:
    blocks: list[str] = []
    for position, hit in enumerate(hits, start=1):
        header = f"[{position}] {hit.chunk.source_file}"
        if hit.chunk.section_header:
            header += f" | {hit.chunk.section_header}"
        blocks.append(f"{header}\n{hit.chunk.text}")
    return blocks
