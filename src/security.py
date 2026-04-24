from __future__ import annotations

import sqlite3
import time
from dataclasses import dataclass
from datetime import datetime, timezone

from src.config import ACCESS_CODE, DAILY_QUERY_LIMIT, QUERY_COOLDOWN_SECONDS, USAGE_DB_PATH


@dataclass
class GateDecision:
    allowed: bool
    message: str = ""


def _connection() -> sqlite3.Connection:
    conn = sqlite3.connect(USAGE_DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS daily_usage (
            day TEXT PRIMARY KEY,
            count INTEGER NOT NULL
        )
        """
    )
    return conn


def today_key() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def get_daily_usage() -> int:
    conn = _connection()
    try:
        row = conn.execute("SELECT count FROM daily_usage WHERE day = ?", (today_key(),)).fetchone()
        return int(row[0]) if row else 0
    finally:
        conn.close()


def record_query() -> None:
    conn = _connection()
    try:
        conn.execute(
            """
            INSERT INTO daily_usage(day, count)
            VALUES(?, 1)
            ON CONFLICT(day) DO UPDATE SET count = count + 1
            """,
            (today_key(),),
        )
        conn.commit()
    finally:
        conn.close()


def access_code_valid(candidate: str) -> bool:
    return not ACCESS_CODE or candidate == ACCESS_CODE


def enforce_cooldown(last_query_at: float | None) -> GateDecision:
    if not last_query_at:
        return GateDecision(True)

    remaining = QUERY_COOLDOWN_SECONDS - int(time.time() - last_query_at)
    if remaining > 0:
        return GateDecision(False, f"Wait {remaining}s before sending another question.")
    return GateDecision(True)


def enforce_daily_cap() -> GateDecision:
    used = get_daily_usage()
    if used >= DAILY_QUERY_LIMIT:
        return GateDecision(False, "The public demo has reached today's usage cap. Try again tomorrow.")
    return GateDecision(True)
