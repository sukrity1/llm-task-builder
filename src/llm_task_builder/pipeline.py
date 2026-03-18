import json
from pathlib import Path
from typing import Optional

from llm_task_builder.config import RAG_STORE_PATH
from llm_task_builder.models import Task
from llm_task_builder.generator import generate_task
from llm_task_builder.parser import parse_output
from llm_task_builder.validator import validate_task
from llm_task_builder.fixer import auto_fix
from llm_task_builder.difficulty import validate_difficulty, make_harder
from llm_task_builder.rag import SimpleRAGMemory
from llm_task_builder.io import write_output, archive_task
from llm_task_builder.utils.logging import get_logger, log_event

logger = get_logger(__name__)


def _task_from_dict(raw: dict) -> Task:
    return Task(
        setup_script=raw["setup_script"],
        solution_script=raw["solution_script"],
        grader_script=raw["grader_script"],
        task_yaml=raw["task_yaml"],
        dockerfile=raw["dockerfile"],
    )


def build_task(
    dry_run: bool = False,
    validate_only: bool = False,
    from_json: Optional[str] = None,
    no_rag: bool = False,
    output_dir: Optional[str] = None,
) -> Task:
    memory = None if no_rag else SimpleRAGMemory(RAG_STORE_PATH)

    if from_json:
        raw_text = Path(from_json).read_text(encoding="utf-8")
        raw = parse_output(raw_text)
        log_event("input_mode", {"mode": "from_json", "path": from_json})
    else:
        raw = generate_task()
        log_event("input_mode", {"mode": "llm"})

    task = _task_from_dict(raw)

    issues = validate_task(task)
    if issues:
        logger.info("Validation issues found: %s", issues)
        log_event("validation_issues", {"issues": issues})
        task = auto_fix(task)
        issues = validate_task(task)
        if issues:
            log_event("validation_failed_after_fix", {"issues": issues})
            raise RuntimeError(f"Task still invalid after auto-fix: {issues}")

    diff_issues = validate_difficulty(task)
    if diff_issues:
        logger.info("Difficulty issues found: %s", diff_issues)
        log_event("difficulty_issues", {"issues": diff_issues})
        task = make_harder(task)

    if validate_only or dry_run:
        logger.info("Validation-only or dry-run mode; not writing output.")
        log_event("pipeline_exit", {"mode": "validate_only" if validate_only else "dry_run"})
        return task

    out_path = write_output(task, Path(output_dir) if output_dir else None)
    bundle_path = archive_task(task)
    logger.info("Task archived at %s", bundle_path)
    log_event("write_output", {"output_dir": str(out_path), "archive": str(bundle_path)})

    if memory is not None:
        memory.add(json.dumps(task.to_dict()))
        log_event("rag_add", {"ok": True})

    return task