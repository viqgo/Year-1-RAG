from __future__ import annotations

from typing import Iterable

import anthropic
from openai import OpenAI

from src.config import CHAT_MAX_TOKENS, CHAT_MODEL, EMBED_MODEL, LLM_PROVIDER


_openai_client: OpenAI | None = None
_anthropic_client: anthropic.Anthropic | None = None


def get_client() -> OpenAI:
    global _openai_client
    if _openai_client is None:
        _openai_client = OpenAI()
    return _openai_client


def get_anthropic_client() -> anthropic.Anthropic:
    global _anthropic_client
    if _anthropic_client is None:
        _anthropic_client = anthropic.Anthropic()
    return _anthropic_client


def embed_texts(texts: list[str]) -> list[list[float]]:
    response = get_client().embeddings.create(model=EMBED_MODEL, input=texts)
    return [item.embedding for item in response.data]


def answer_question(
    query: str,
    context_blocks: Iterable[str],
    history: list[dict[str, str]] | None = None,
) -> str:
    context = "\n\n---\n\n".join(context_blocks) if context_blocks else "(No relevant note passages found.)"
    system_prompt = """
You are NOTES.ai, an AI study assistant for a private school-notes knowledge base.

Structure every answer in two short sections:

1. From your notes
- Use the provided note context as the primary source of truth.
- Cite notes inline with the file names shown in the context, for example [Topic 1.md].
- If the notes are incomplete, say clearly what they do and do not cover.

2. Extra context
- If the user asks for more context, more detail, or asks something the notes only partly cover, add a short supplemental explanation from general knowledge.
- Label this section clearly as extra context beyond the notes.
- Keep it concise and useful.
- Do not invent note citations for facts that are not in the notes.

Be direct, accurate, and helpful.
""".strip()
    user_message = f"Context from notes:\n\n{context}\n\nQuestion: {query}"

    if LLM_PROVIDER == "anthropic":
        messages: list[dict[str, str]] = []
        if history:
            messages.extend(history)
        messages.append({"role": "user", "content": user_message})
        anthropic_models = [CHAT_MODEL]
        if CHAT_MODEL != "claude-3-5-haiku-20241022":
            anthropic_models.append("claude-3-5-haiku-20241022")
        if CHAT_MODEL != "claude-3-haiku-20240307":
            anthropic_models.append("claude-3-haiku-20240307")

        response = None
        last_error: Exception | None = None
        for model_name in anthropic_models:
            try:
                response = get_anthropic_client().messages.create(
                    model=model_name,
                    system=system_prompt,
                    temperature=0.2,
                    max_tokens=CHAT_MAX_TOKENS,
                    messages=messages,
                )
                break
            except anthropic.NotFoundError as exc:
                last_error = exc

        if response is not None:
            return "".join(block.text for block in response.content if block.type == "text") or "I could not generate an answer."

        # If Anthropic rejects the configured model on this account, degrade to
        # the OpenAI chat path so the public demo stays up instead of failing.
        if last_error is not None:
            messages = [{"role": "system", "content": system_prompt}]
            if history:
                messages.extend(history)
            messages.append({"role": "user", "content": user_message})
            response = get_client().chat.completions.create(
                model="gpt-4.1-nano",
                messages=messages,
                temperature=0.2,
                max_tokens=CHAT_MAX_TOKENS,
            )
            return response.choices[0].message.content or "I could not generate an answer."

    messages = [{"role": "system", "content": system_prompt}]
    if history:
        messages.extend(history)
    messages.append({"role": "user", "content": user_message})

    response = get_client().chat.completions.create(
        model=CHAT_MODEL,
        messages=messages,
        temperature=0.2,
        max_tokens=CHAT_MAX_TOKENS,
    )
    return response.choices[0].message.content or "I could not generate an answer."
