from __future__ import annotations

import os
import time
import uuid

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

for key in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "APP_ACCESS_CODE"):
    if key not in os.environ:
        try:
            os.environ[key] = st.secrets[key]
        except (KeyError, FileNotFoundError, AttributeError):
            pass

from src.config import (  # noqa: E402
    APP_TAGLINE,
    APP_TITLE,
    DAILY_QUERY_LIMIT,
    QUERY_COOLDOWN_SECONDS,
    SESSION_QUERY_LIMIT,
)
from src.index_store import index_exists, load_index  # noqa: E402
from src.llm import answer_question  # noqa: E402
from src.rag import context_blocks, list_subjects, retrieve  # noqa: E402
from src.security import access_code_valid, enforce_cooldown, enforce_daily_cap, get_daily_usage, record_query  # noqa: E402


def inject_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

        :root {
            --bg: #f5f3ee;
            --surface: rgba(255, 255, 255, 0.78);
            --surface-strong: rgba(255, 255, 255, 0.92);
            --border: rgba(31, 41, 55, 0.08);
            --text: #172033;
            --muted: #62708a;
            --accent: #123a72;
            --accent-soft: rgba(18, 58, 114, 0.08);
            --shadow: 0 20px 60px rgba(22, 30, 45, 0.08);
            --radius-lg: 24px;
            --radius-md: 18px;
            --radius-sm: 12px;
        }

        html, body, [class*="css"]  {
            font-family: "Manrope", sans-serif;
            color: var(--text);
        }

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(18, 58, 114, 0.08), transparent 30%),
                radial-gradient(circle at top right, rgba(180, 162, 127, 0.12), transparent 28%),
                linear-gradient(180deg, #f8f6f1 0%, var(--bg) 100%);
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        [data-testid="stToolbar"] {
            right: 1rem;
        }

        #MainMenu, footer {
            visibility: hidden;
        }

        .block-container {
            max-width: 980px;
            padding-top: 2.2rem;
            padding-bottom: 2rem;
        }

        [data-testid="stSidebar"] {
            background: rgba(248, 246, 241, 0.86);
            border-right: 1px solid rgba(23, 32, 51, 0.06);
        }

        [data-testid="stSidebar"] .block-container {
            padding-top: 1.6rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .hero-card {
            padding: 1.35rem 1.5rem;
            border: 1px solid var(--border);
            border-radius: var(--radius-lg);
            background: linear-gradient(180deg, rgba(255,255,255,0.88), rgba(255,255,255,0.72));
            box-shadow: var(--shadow);
            backdrop-filter: blur(16px);
            margin-bottom: 1rem;
        }

        .hero-eyebrow {
            display: none;
        }

        .hero-title {
            font-size: 2.25rem;
            line-height: 1.02;
            letter-spacing: -0.04em;
            margin: 0 0 0.6rem 0;
            font-weight: 800;
            color: var(--text);
        }

        .hero-subtitle {
            margin: 0;
            max-width: 720px;
            color: var(--muted);
            font-size: 1rem;
            line-height: 1.6;
        }

        .hero-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 0.6rem;
            margin-top: 1rem;
        }

        .meta-pill {
            padding: 0.5rem 0.8rem;
            background: rgba(255,255,255,0.74);
            border: 1px solid var(--border);
            border-radius: 999px;
            color: var(--muted);
            font-size: 0.84rem;
            font-weight: 600;
        }

        .sidebar-card {
            padding: 0.9rem 1rem;
            border: 1px solid var(--border);
            border-radius: var(--radius-md);
            background: var(--surface);
            box-shadow: 0 12px 30px rgba(22, 30, 45, 0.04);
            margin-bottom: 0.9rem;
        }

        .sidebar-kicker {
            color: var(--muted);
            text-transform: uppercase;
            letter-spacing: 0.08em;
            font-size: 0.72rem;
            font-weight: 800;
            margin-bottom: 0.35rem;
        }

        .sidebar-metric {
            color: var(--text);
            font-size: 1.05rem;
            font-weight: 700;
        }

        .sidebar-note {
            color: var(--muted);
            font-size: 0.82rem;
            margin-top: 0.35rem;
            line-height: 1.45;
        }

        .message-row {
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            margin-bottom: 0.8rem;
        }

        .message-avatar {
            width: 3rem;
            height: 3rem;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.05rem;
            font-weight: 800;
            box-shadow: 0 10px 24px rgba(22, 30, 45, 0.08);
            flex: 0 0 auto;
        }

        .message-avatar-user {
            background: #dbeafe;
            color: #2563eb;
        }

        .message-avatar-assistant {
            background: #123a72;
            color: #ffffff;
        }

        .message-content {
            padding-top: 0.2rem;
        }

        .message-content p,
        .message-content li {
            font-size: 0.98rem;
            line-height: 1.7;
            color: var(--text);
        }

        [data-testid="stSelectbox"] > div,
        [data-testid="stTextInput"] > div,
        [data-testid="stChatInput"] textarea {
            border-radius: 16px !important;
        }

        [data-testid="stSelectbox"] label,
        [data-testid="stCheckbox"] label,
        [data-testid="stTextInput"] label {
            font-weight: 700;
            color: var(--text);
        }

        [data-testid="stChatInput"] {
            background: transparent;
        }

        [data-testid="stChatInput"] > div {
            border-radius: 22px;
            border: 1px solid var(--border);
            background: #ffffff !important;
            box-shadow: var(--shadow);
        }

        [data-testid="stChatInput"] > div > div,
        [data-testid="stChatInput"] form,
        [data-testid="stChatInput"] form > div,
        [data-testid="stChatInput"] div[data-testid="stChatInputTextArea"],
        [data-testid="stChatInput"] div[data-testid="stChatInputTextArea"] > div,
        [data-testid="stChatInput"] div[data-baseweb="textarea"],
        [data-testid="stChatInput"] div[data-baseweb="base-input"],
        [data-testid="stChatInput"] div[data-baseweb="input"],
        [data-testid="stChatInput"] section {
            background: #ffffff !important;
            border-radius: 22px !important;
        }

        [data-testid="stChatInput"] textarea,
        [data-testid="stChatInput"] textarea:focus,
        [data-testid="stChatInput"] textarea:active,
        [data-testid="stChatInput"] textarea::placeholder {
            background: #ffffff !important;
        }

        .prompt-suggestions {
            position: relative;
            height: 1.4rem;
            margin: 0;
            overflow: hidden;
            pointer-events: none;
            z-index: 1;
        }

        .prompt-suggestion {
            position: absolute;
            left: 1.2rem;
            top: 0.95rem;
            color: rgba(23, 32, 51, 0.34);
            font-size: 0.88rem;
            font-weight: 600;
            opacity: 0;
            animation: promptFade 12s infinite;
            white-space: nowrap;
        }

        .prompt-suggestion:nth-child(1) { animation-delay: 0s; }
        .prompt-suggestion:nth-child(2) { animation-delay: 4s; }
        .prompt-suggestion:nth-child(3) { animation-delay: 8s; }

        @keyframes promptFade {
            0% { opacity: 0; transform: translateY(8px); }
            8% { opacity: 1; transform: translateY(0); }
            25% { opacity: 1; transform: translateY(0); }
            33% { opacity: 0; transform: translateY(-8px); }
            100% { opacity: 0; transform: translateY(-8px); }
        }

        .chat-input-hints-wrap {
            position: relative;
            margin-bottom: -2.35rem;
            height: 2.35rem;
            z-index: 2;
        }

        .prompt-inline-bar {
            display: flex;
            align-items: center;
            min-height: 2.2rem;
            padding: 0 0.2rem;
            margin: 0.1rem 0 0.55rem 0.15rem;
        }

        .stAlert {
            border-radius: 18px;
            border: 1px solid var(--border);
        }

        .stExpander {
            border: 1px solid var(--border) !important;
            border-radius: 18px !important;
            background: rgba(255,255,255,0.62);
        }

        @media (max-width: 900px) {
            .block-container {
                padding-top: 1.35rem;
            }

            .hero-title {
                font-size: 1.85rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero() -> None:
    st.markdown(
        f"""
        <section class="hero-card">
            <h1 class="hero-title">{APP_TITLE}</h1>
            <p class="hero-subtitle">{APP_TAGLINE}</p>
            <div class="hero-meta">
                <span class="meta-pill">Grounded in your markdown notes</span>
                <span class="meta-pill">Subject filters + source surfacing</span>
                <span class="meta-pill">Public demo controls enabled</span>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_message_shell(role: str):
    avatar_class = "message-avatar-user" if role == "user" else "message-avatar-assistant"
    avatar_label = "U" if role == "user" else "AI"

    left, right = st.columns([1, 18], vertical_alignment="top")
    with left:
        st.markdown(
            f'<div class="message-avatar {avatar_class}">{avatar_label}</div>',
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            '<div class="message-content">',
            unsafe_allow_html=True,
        )
    return right


def close_message_shell(container) -> None:
    with container:
        st.markdown("</div>", unsafe_allow_html=True)


st.set_page_config(page_title=APP_TITLE, page_icon="📚")
inject_styles()
render_hero()


@st.cache_resource(show_spinner=False)
def cached_index():
    return load_index()


if "history" not in st.session_state:
    st.session_state.history = []
if "session_query_count" not in st.session_state:
    st.session_state.session_query_count = 0
if "last_query_at" not in st.session_state:
    st.session_state.last_query_at = None
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "access_granted" not in st.session_state:
    st.session_state.access_granted = False

if not index_exists():
    st.error("Index files are missing. Run `python -m src.ingest` before launching the app.")
    st.stop()

index = cached_index()
subjects = ["All subjects"] + list_subjects(index)

with st.sidebar:
    selected_subject = st.selectbox("Subject", subjects, index=0)
    show_chunks = st.checkbox("Show retrieved chunks", value=False)
    st.divider()
    session_usage_slot = st.empty()
    daily_usage_slot = st.empty()
    session_usage_slot.markdown(
        f"""
        <div class="sidebar-card">
            <div class="sidebar-kicker">Session usage</div>
            <div class="sidebar-metric">{st.session_state.session_query_count}/{SESSION_QUERY_LIMIT}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    daily_usage_slot.markdown(
        f"""
        <div class="sidebar-card">
            <div class="sidebar-kicker">Shared daily usage</div>
            <div class="sidebar-metric">{get_daily_usage()}/{DAILY_QUERY_LIMIT}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="sidebar-card">
            <div class="sidebar-kicker">Cooldown</div>
            <div class="sidebar-metric">{QUERY_COOLDOWN_SECONDS}s</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    needs_code = "APP_ACCESS_CODE" in os.environ and bool(os.environ["APP_ACCESS_CODE"])
    if needs_code and not st.session_state.access_granted:
        access_code = st.text_input("Access code", type="password")
        if st.button("Unlock demo", use_container_width=True):
            st.session_state.access_granted = access_code_valid(access_code)
            if not st.session_state.access_granted:
                st.error("Wrong access code.")

if needs_code and not st.session_state.access_granted:
    st.info("This public demo is locked behind an access code.")
    st.stop()

for message in st.session_state.history:
    container = render_message_shell(message["role"])
    with container:
        st.markdown(message["content"])
    close_message_shell(container)

session_limit_reached = st.session_state.session_query_count >= SESSION_QUERY_LIMIT
st.markdown(
    """
    <div class="prompt-inline-bar" aria-hidden="true">
        <div class="prompt-suggestions">
            <div class="prompt-suggestion">Try: Summarize Topic 6 in simple terms</div>
            <div class="prompt-suggestion">Try: Explain this concept with a real example</div>
            <div class="prompt-suggestion">Try: Compare Microeconomics and Organizational Behaviour ideas</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
query = st.chat_input("Ask about your notes...", disabled=session_limit_reached)

if session_limit_reached:
    st.warning("This browser session reached the demo limit.")

if query:
    cooldown = enforce_cooldown(st.session_state.last_query_at)
    daily_cap = enforce_daily_cap()

    if not cooldown.allowed:
        st.warning(cooldown.message)
        st.stop()
    if not daily_cap.allowed:
        st.warning(daily_cap.message)
        st.stop()

    st.session_state.session_query_count += 1
    st.session_state.last_query_at = time.time()
    session_usage_slot.markdown(
        f"""
        <div class="sidebar-card">
            <div class="sidebar-kicker">Session usage</div>
            <div class="sidebar-metric">{st.session_state.session_query_count}/{SESSION_QUERY_LIMIT}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    subject = None if selected_subject == "All subjects" else selected_subject

    st.session_state.history.append({"role": "user", "content": query})
    user_container = render_message_shell("user")
    with user_container:
        st.markdown(query)
    close_message_shell(user_container)

    assistant_container = render_message_shell("assistant")
    with assistant_container:
        try:
            with st.spinner("Searching notes..."):
                hits = retrieve(query=query, index=index, subject=subject)
                response = answer_question(
                    query=query,
                    context_blocks=context_blocks(hits),
                    history=st.session_state.history[:-1],
                )
                record_query()
                daily_usage_slot.markdown(
                    f"""
                    <div class="sidebar-card">
                        <div class="sidebar-kicker">Shared daily usage</div>
                        <div class="sidebar-metric">{get_daily_usage()}/{DAILY_QUERY_LIMIT}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.markdown(response)

            if hits:
                with st.expander("Sources"):
                    seen: set[str] = set()
                    for hit in hits:
                        source_key = f"{hit.chunk.source_file}|{hit.chunk.section_header}"
                        if source_key in seen:
                            continue
                        seen.add(source_key)
                        label = f"**{hit.chunk.source_file}**"
                        if hit.chunk.section_header:
                            label += f" | *{hit.chunk.section_header}*"
                        st.markdown(f"- {label}  `(similarity={hit.similarity:.3f}, subject={hit.chunk.subject})`")

            if show_chunks:
                with st.expander("Retrieved chunks"):
                    for idx, hit in enumerate(hits, start=1):
                        st.markdown(
                            f"**[{idx}] {hit.chunk.source_file}** | "
                            f"*{hit.chunk.section_header or 'No section'}* | similarity={hit.similarity:.3f}"
                        )
                        st.code(hit.chunk.text[:1200] + ("..." if len(hit.chunk.text) > 1200 else ""))
        except Exception as exc:
            st.session_state.session_query_count -= 1
            session_usage_slot.markdown(
                f"""
                <div class="sidebar-card">
                    <div class="sidebar-kicker">Session usage</div>
                    <div class="sidebar-metric">{st.session_state.session_query_count}/{SESSION_QUERY_LIMIT}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.error(
                "Request failed. Check your API keys and network connection, then try again. "
                f"Details: {type(exc).__name__}: {exc}"
            )
            response = ""
    close_message_shell(assistant_container)

    if response:
        st.session_state.history.append({"role": "assistant", "content": response})
