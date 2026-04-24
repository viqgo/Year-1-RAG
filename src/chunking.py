from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from pathlib import Path

import tiktoken

from src.config import (
    CHUNK_OVERLAP_TOKENS,
    CHUNK_SIZE_TOKENS,
    MIN_WORDS_PER_CHUNK,
    NOTES_DIR,
    SUBJECT_PARENT_FOLDER,
)


_ENCODER = tiktoken.get_encoding("cl100k_base")
_HEADER_RE = re.compile(r"^(#{1,6})\s+(.*)$", re.MULTILINE)


@dataclass
class NoteChunk:
    text: str
    subject: str
    source_file: str
    section_header: str
    chunk_index: int


def iter_markdown_files(root: Path = NOTES_DIR) -> list[Path]:
    return sorted(
        path for path in root.rglob("*.md") if not any(part.startswith(".") for part in path.parts)
    )


def subject_from_path(path: Path) -> str:
    parts = path.relative_to(NOTES_DIR).parts
    if SUBJECT_PARENT_FOLDER in parts:
        idx = parts.index(SUBJECT_PARENT_FOLDER)
        if idx + 1 < len(parts):
            return parts[idx + 1]
    return "unknown"


def split_by_headers(text: str) -> list[tuple[str, str]]:
    matches = list(_HEADER_RE.finditer(text))
    if not matches:
        cleaned = text.strip()
        return [("", cleaned)] if cleaned else []

    sections: list[tuple[str, str]] = []
    if matches[0].start() > 0:
        intro = text[: matches[0].start()].strip()
        if intro:
            sections.append(("Introduction", intro))

    for idx, match in enumerate(matches):
        header = match.group(2).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if body:
            sections.append((header, body))
    return sections


def _window_tokens(tokens: list[int]) -> list[list[int]]:
    step = CHUNK_SIZE_TOKENS - CHUNK_OVERLAP_TOKENS
    if step <= 0:
        raise ValueError("CHUNK_OVERLAP_TOKENS must be smaller than CHUNK_SIZE_TOKENS.")

    windows: list[list[int]] = []
    start = 0
    total = len(tokens)
    while start < total:
        windows.append(tokens[start : start + CHUNK_SIZE_TOKENS])
        if start + CHUNK_SIZE_TOKENS >= total:
            break
        start += step
    return windows


def chunk_document(text: str, subject: str, source_file: str) -> list[NoteChunk]:
    chunks: list[NoteChunk] = []
    chunk_index = 0

    for header, body in split_by_headers(text):
        if len(body.split()) < MIN_WORDS_PER_CHUNK:
            continue

        token_ids = _ENCODER.encode(body)
        for window in _window_tokens(token_ids):
            piece = _ENCODER.decode(window).strip()
            if len(piece.split()) < MIN_WORDS_PER_CHUNK:
                continue
            chunks.append(
                NoteChunk(
                    text=piece,
                    subject=subject,
                    source_file=source_file,
                    section_header=header,
                    chunk_index=chunk_index,
                )
            )
            chunk_index += 1

    return chunks


def chunk_all_notes() -> list[NoteChunk]:
    chunks: list[NoteChunk] = []
    for path in iter_markdown_files():
        text = path.read_text(encoding="utf-8")
        subject = subject_from_path(path)
        source_file = str(path.relative_to(NOTES_DIR))
        chunks.extend(chunk_document(text=text, subject=subject, source_file=source_file))
    return chunks


def chunk_to_dict(chunk: NoteChunk) -> dict[str, str | int]:
    return asdict(chunk)
