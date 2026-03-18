from __future__ import annotations

import re

from ..models import Task

FORBIDDEN_TOOLS = ["grep", "awk", "sed", "find", "xargs"]
REQUIRED_SHELL_PREFIX = "#!/usr/bin/env bash"


def _ensure_bash_shebang(script: str) -> str:
    script = script.strip()
    if not script:
        return REQUIRED_SHELL_PREFIX
    if not script.startswith(REQUIRED_SHELL_PREFIX):
        return REQUIRED_SHELL_PREFIX + "\n" + script
    return script


def _remove_forbidden_lines(script: str) -> str:
    lines = script.splitlines()
    kept: list[str] = []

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
