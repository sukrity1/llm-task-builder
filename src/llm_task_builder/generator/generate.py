from pathlib import Path

import requests
from dotenv import load_dotenv

from llm_task_builder.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_MODEL,
    OPENROUTER_URL,
    MAX_RETRIES,
    REQUEST_TIMEOUT_SECONDS,
)
from llm_task_builder.parser import parse_output
from llm_task_builder.utils.logging import log_event

load_dotenv()


def _read_prompt() -> str:
    prompt_path = Path(__file__).resolve().parents[1] / "templates" / "prompt_v3_2.txt"
    return prompt_path.read_text(encoding="utf-8")


def _call_llm() -> str:
    if not OPENROUTER_API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is missing. Set it in your environment or .env file.")

    prompt = _read_prompt()

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": OPENROUTER_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
    }

    log_event("llm_request", {"model": OPENROUTER_MODEL})

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        json=payload,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()

    data = response.json()
    try:
        content = data["choices"][0]["message"]["content"]
        log_event("llm_response", {"ok": True})
        return content
    except Exception as exc:
        log_event("llm_response", {"ok": False, "data_keys": list(data.keys())})
        raise RuntimeError(f"Unexpected OpenRouter response shape: {data}") from exc


def generate_task() -> dict:
    last_error = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            raw = _call_llm()
            parsed = parse_output(raw)
            log_event("generation_success", {"attempt": attempt})
            return parsed
        except Exception as exc:
            last_error = exc
            log_event("generation_retry", {"attempt": attempt, "error": str(exc)})
    raise RuntimeError(f"Failed to generate valid task after {MAX_RETRIES} attempts: {last_error}")