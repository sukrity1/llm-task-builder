from __future__ import annotations

import re
from typing import List

from ..models import Task

FORBIDDEN_TOOLS = ["grep", "awk", "sed", "find", "xargs"]
REQUIRED_SHELL_PREFIX = "#!/usr/bin/env bash"


def _contains_forbidden_tool(script: str) -> List[str]:
    found: List[str] = []
    for tool in FORBIDDEN_TOOLS:
        if re.search(rf"\b{re.escape(tool)}\b", script):
            found.append(tool)
    return found


def _ensure_bash_shebang(script: str) -> str:
    script = script.strip()
    if not script:
        return REQUIRED_SHELL_PREFIX
    if not script.startswith(REQUIRED_SHELL_PREFIX):
        return REQUIRED_SHELL_PREFIX + "\n" + script
    return script


def validate_task(task: Task) -> List[str]:
    errors: List[str] = []

    if not task.setup_script.strip():
        errors.append("setup_script is empty")
    if not task.solution_script.strip():
        errors.append("solution_script is empty")
    if not task.grader_script.strip():
        errors.append("grader_script is empty")
    if not task.task_yaml.strip():
        errors.append("task_yaml is empty")
    if not task.dockerfile.strip():
        errors.append("dockerfile is empty")

    for name, script in [
        ("setup_script", task.setup_script),
        ("solution_script", task.solution_script),
    ]:
        forbidden = _contains_forbidden_tool(script)
        if forbidden:
            errors.append(f"{name} contains forbidden tools: {', '.join(forbidden)}")

    if "FROM " not in task.dockerfile:
        errors.append("dockerfile missing FROM instruction")

    if ":latest" in task.dockerfile:
        errors.append("dockerfile uses latest tag, pin an explicit version")

    return errors


def _remove_forbidden_lines(script: str) -> str:
    lines = script.splitlines()
    kept: List[str] = []
    for line in lines:
        if any(re.search(rf"\b{re.escape(tool)}\b", line) for tool in FORBIDDEN_TOOLS):
            continue
        kept.append(line)
    return "\n".join(kept).strip()


def auto_fix(task: Task) -> Task:
    setup_clean = _remove_forbidden_lines(task.setup_script)
    solution_clean = _remove_forbidden_lines(task.solution_script)

    return Task(
        setup_script=_ensure_bash_shebang(setup_clean),
        solution_script=_ensure_bash_shebang(solution_clean),
        grader_script=task.grader_script.strip(),
        task_yaml=task.task_yaml.strip(),
        dockerfile=task.dockerfile.strip(),
    )
