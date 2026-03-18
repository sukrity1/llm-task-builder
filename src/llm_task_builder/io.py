import json
from datetime import datetime
from pathlib import Path

from llm_task_builder.config import DEFAULT_OUTPUT_DIR, STORAGE_DIR, GENERATION_HISTORY_PATH
from llm_task_builder.models import Task


def write_output(task: Task, output_dir: Path | None = None) -> Path:
    target = output_dir or DEFAULT_OUTPUT_DIR
    target.mkdir(parents=True, exist_ok=True)

    (target / "setup.sh").write_text(task.setup_script, encoding="utf-8")
    (target / "solution.sh").write_text(task.solution_script, encoding="utf-8")
    (target / "grader.py").write_text(task.grader_script, encoding="utf-8")
    (target / "task.yaml").write_text(task.task_yaml, encoding="utf-8")
    (target / "Dockerfile").write_text(task.dockerfile, encoding="utf-8")
    return target


def archive_task(task: Task) -> Path:
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    bundle_path = STORAGE_DIR / f"task_{ts}.json"
    bundle_path.write_text(json.dumps(task.to_dict(), indent=2), encoding="utf-8")

    with GENERATION_HISTORY_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"timestamp": ts, "path": str(bundle_path)}) + "\n")

    return bundle_path