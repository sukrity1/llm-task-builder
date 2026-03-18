import json

REQUIRED_KEYS = {
    "setup_script",
    "solution_script",
    "grader_script",
    "task_yaml",
    "dockerfile",
}


def parse_output(raw: str) -> dict:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON from model/output: {exc}") from exc

    if not isinstance(data, dict):
        raise ValueError("Parsed output must be a JSON object")

    keys = set(data.keys())
    missing = REQUIRED_KEYS - keys
    extra = keys - REQUIRED_KEYS

    if missing:
        raise ValueError(f"Missing required keys: {sorted(missing)}")
    if extra:
        raise ValueError(f"Unexpected extra keys: {sorted(extra)}")

    for key in REQUIRED_KEYS:
        if not isinstance(data[key], str):
            raise ValueError(f"Key '{key}' must be a string")

    return data