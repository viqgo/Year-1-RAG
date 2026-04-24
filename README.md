# NOTES.ai

A RAG (Retrieval-Augmented Generation) chatbot that lets you ask questions across your markdown study notes and get grounded, cited answers.

Instead of searching through files manually, you ask a question in plain English and the app finds the most relevant passages from your notes, feeds them to an LLM, and returns an answer that cites its sources.

---

## How it works

There are two phases: **indexing** (runs once) and **querying** (runs every time you ask a question).

### Phase 1 — Indexing (`src/ingest.py`)

Before the app can answer anything, it needs to process your notes into a searchable format.

1. **Chunking** — Each markdown file is split into sections by heading, then further divided into overlapping token windows (450 tokens, 100 overlap). This gives the retriever small, focused passages rather than entire documents.
2. **Embedding** — Every chunk is converted into a vector (a list of numbers) using OpenAI's `text-embedding-3-small` model. Semantically similar text produces similar vectors.
3. **Saving the index** — The chunks and their vectors are saved to `data/index/` as JSON and NumPy files so the app loads instantly on startup without re-embedding.

### Phase 2 — Querying (every chat message)

1. **Embed the query** — Your question is converted to a vector using the same embedding model.
2. **Retrieve** — The app computes cosine similarity between your query vector and every chunk vector, and returns the top-K most similar chunks above a minimum similarity threshold.
3. **Generate** — The retrieved chunks are assembled into a context block and sent to Claude (Anthropic Haiku by default) along with your question. The model answers using the notes as its primary source, with a clearly labeled supplemental section if the notes don't fully cover the topic.

```
Your question
     │
     ▼
[Embed query] ──► [Cosine similarity vs. all chunks] ──► [Top-K chunks]
                                                                │
                                                                ▼
                                                    [LLM answers with context]
                                                                │
                                                                ▼
                                                    Answer with cited sources
```

---

## Project structure

```
.
├── app.py                  # Streamlit UI and chat logic
├── data/
│   └── index/
│       ├── chunks.json     # Serialized note chunks (generated)
│       ├── embeddings.npy  # Embedding matrix (generated)
│       └── manifest.json   # Index metadata (generated)
├── ESADE_md/               # Your markdown notes go here
├── src/
│   ├── __init__.py
│   ├── chunking.py         # Splits markdown files into chunks
│   ├── config.py           # All settings (models, thresholds, limits)
│   ├── index_store.py      # Save/load the index from disk
│   ├── ingest.py           # One-time script to build the index
│   ├── llm.py              # OpenAI (embeddings) + Anthropic (answers)
│   ├── rag.py              # Retrieval logic (cosine similarity search)
│   └── security.py         # Rate limiting and access code enforcement
├── requirements.txt
└── .env                    # Your API keys (never commit this)
```

---

## Local setup

### 1. Clone and create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add your API keys

Create a `.env` file in the project root:

```
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

Both are required — OpenAI handles embeddings, Anthropic handles answers.

### 3. Add your notes

Put your markdown files inside `ESADE_md/`. The app expects notes organised under a subfolder called `1.1` for subject detection, like:

```
ESADE_md/
└── 1.1/
    ├── Microeconomics/
    │   └── topic1.md
    └── Statistics/
        └── week2.md
```

### 4. Build the index

```bash
python -m src.ingest
```

This processes all your markdown files, embeds them, and saves the index to `data/index/`. You only need to rerun this when your notes change.

### 5. Run the app

```bash
streamlit run app.py
```

---

## Configuration

All settings live in `src/config.py` and can be overridden via environment variables.

| Variable | Default | What it does |
|---|---|---|
| `CHAT_MODEL` | `claude-3-5-haiku-20241022` | LLM for generating answers |
| `EMBED_MODEL` | `text-embedding-3-small` | OpenAI model for embeddings |
| `CHUNK_SIZE_TOKENS` | `450` | Max tokens per chunk |
| `CHUNK_OVERLAP_TOKENS` | `100` | Overlap between consecutive chunks |
| `TOP_K` | `6` | Number of chunks retrieved per query |
| `MIN_SIMILARITY` | `0.38` | Minimum cosine similarity to include a chunk |
| `SESSION_QUERY_LIMIT` | `3` | Max questions per browser session |
| `DAILY_QUERY_LIMIT` | `30` | Shared daily cap across all users |
| `QUERY_COOLDOWN_SECONDS` | `10` | Seconds between queries |
| `APP_ACCESS_CODE` | _(empty)_ | Optional password to lock the demo |

**Tuning tip:** If the app says "no relevant passages found" too often, lower `MIN_SIMILARITY`. If it returns irrelevant chunks, raise it.

---

## Deploying to Streamlit Community Cloud

1. Push the repo to GitHub — including `data/index/` (the pre-built index files).
2. In Streamlit Cloud, set `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, and optionally `APP_ACCESS_CODE` as app secrets.
3. Deploy. No reindexing needed at runtime.

If your notes change after deploying, rebuild the index locally and push the updated `data/index/` files.

---

## Stack

| Layer | Technology |
|---|---|
| UI | Streamlit |
| Embeddings | OpenAI `text-embedding-3-small` |
| Answer model | Anthropic Claude Haiku |
| Retrieval | Local cosine similarity (NumPy) |
| Chunking | tiktoken + regex header splitting |