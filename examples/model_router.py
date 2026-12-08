"""
Multi-Model Fallback Router with SQLite Telemetry (Zero-Dependency Starter)
---------------------------------------------------------------------------
Routes LLM requests across OpenAI-compatible endpoints (OpenRouter, Groq,
Cloudflare AI Gateway, local routers) with automatic fallback on 429/503
and local SQLite latency/token tracking.
"""

from __future__ import annotations

import json
import os
import sqlite3
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ModelRoute:
    name: str
    base_url: str
    api_key_env: str
    model_id: str
    timeout_sec: int = 30


DEFAULT_ROUTES = [
    ModelRoute("primary-fast", "https://api.example-a.com/v1", "PROVIDER_A_KEY", "fast-flash"),
    ModelRoute("fallback-budget", "https://api.example-b.com/v1", "PROVIDER_B_KEY", "budget-flash"),
    ModelRoute("fallback-backup", "https://api.example-c.com/v1", "PROVIDER_C_KEY", "open-instruct"),
]


def init_telemetry_db(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS llm_calls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ts TEXT NOT NULL,
                route_name TEXT NOT NULL,
                model_id TEXT NOT NULL,
                status_code INTEGER NOT NULL,
                latency_ms INTEGER NOT NULL,
                prompt_tokens INTEGER DEFAULT 0,
                completion_tokens INTEGER DEFAULT 0,
                error TEXT
            )
            """
        )


def log_call(
    db_path: Path,
    route: ModelRoute,
    status_code: int,
    latency_ms: int,
    prompt_tokens: int = 0,
    completion_tokens: int = 0,
    error: str | None = None,
) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO llm_calls (ts, route_name, model_id, status_code, latency_ms, prompt_tokens, completion_tokens, error)
            VALUES (datetime('now'), ?, ?, ?, ?, ?, ?, ?)
            """,
            (route.name, route.model_id, status_code, latency_ms, prompt_tokens, completion_tokens, error),
        )


def chat_with_fallback(
    messages: list[dict[str, str]],
    routes: list[ModelRoute] = DEFAULT_ROUTES,
    db_path: Path = Path("telemetry.db"),
    retryable_statuses: tuple[int, ...] = (408, 429, 500, 502, 503, 504),
) -> dict[str, Any]:
    """Try each configured route in order until one succeeds."""
    init_telemetry_db(db_path)
    last_error: Exception | None = None

    for route in routes:
        api_key = os.getenv(route.api_key_env, "")
        if not api_key:
            continue

        payload = json.dumps({"model": route.model_id, "messages": messages}).encode("utf-8")
        req = urllib.request.Request(
            f"{route.base_url.rstrip('/')}/chat/completions",
            data=payload,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        t0 = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=route.timeout_sec) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                latency = int((time.perf_counter() - t0) * 1000)
                usage = body.get("usage") or {}
                log_call(
                    db_path,
                    route,
                    resp.status,
                    latency,
                    int(usage.get("prompt_tokens") or 0),
                    int(usage.get("completion_tokens") or 0),
                )
                return {"route": route.name, "model": route.model_id, "response": body}
        except urllib.error.HTTPError as exc:
            latency = int((time.perf_counter() - t0) * 1000)
            log_call(db_path, route, exc.code, latency, error=str(exc))
            last_error = exc
            if exc.code not in retryable_statuses:
                raise
        except Exception as exc:
            latency = int((time.perf_counter() - t0) * 1000)
            log_call(db_path, route, 0, latency, error=str(exc))
            last_error = exc

    raise RuntimeError(f"All fallback routes failed. Last error: {last_error}")


if __name__ == "__main__":
    print("Set PROVIDER_A_KEY / PROVIDER_B_KEY env vars and import chat_with_fallback().")
