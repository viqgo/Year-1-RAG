# NOTES.ai

A simple RAG chatbot over the markdown notes in `ESADE_md/`, designed for Streamlit deployment and cheap public demos under the product name `NOTES.ai`.

## What changed from the older project

- Reuses the same note corpus and the same basic RAG flow.
- Drops Chroma Cloud to reduce moving parts.
- Uses a local saved embedding index in `data/index/`.
- Adds simple abuse controls for a public demo:
  - optional access code
  - per-session query limit
  - shared daily query limit
  - cooldown between prompts

## Stack

- UI: Streamlit
- Embeddings: OpenAI `text-embedding-3-small`
- Answer model: Anthropic Haiku by default
- Retrieval: local cosine similarity over saved embeddings

The answer layer is configurable through environment variables. By default the app uses `claude-3-5-haiku-20241022` for responses and `text-embedding-3-small` for embeddings.

## Project layout

```text
.
├── app.py
├── data/
├── ESADE_md/
├── src/
│   ├── chunking.py
│   ├── config.py
│   ├── index_store.py
│   ├── ingest.py
│   ├── llm.py
│   ├── rag.py
│   └── security.py
└── .streamlit/
```

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m src.ingest
streamlit run app.py
```

## Deploying to Streamlit Community Cloud

1. Push this repo to GitHub.
2. Before deploying, run `python -m src.ingest` locally so `data/index/` is created.
3. Commit `data/index/chunks.json`, `data/index/embeddings.npy`, and `data/index/manifest.json`.
4. In Streamlit Cloud, add `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, and optionally `APP_ACCESS_CODE` in app secrets.

Do not commit your real `.env` or `.streamlit/secrets.toml`.

## Suggested demo protection

- Keep a cheap Haiku model for the public version.
- Use `APP_ACCESS_CODE` if you want to limit access to people you share the code with.
- Keep `SESSION_QUERY_LIMIT` low for the public app.
- Keep `DAILY_QUERY_LIMIT` low enough that you are comfortable paying for a full day of usage.

## Notes

- If the note corpus changes, rerun `python -m src.ingest`.
- If retrieval feels too strict or too loose, tune `MIN_SIMILARITY` in `src/config.py`.
- If the notes are incomplete, the app now adds a clearly labeled extra-context section instead of failing silently.
