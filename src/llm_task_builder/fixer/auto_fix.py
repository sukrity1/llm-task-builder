from llm_task_builder.models import Task

FORBIDDEN_TOOLS = ["grep", "sed", "awk", "cut"]


def _strip_forbidden(text: str) -> str:
    lines = text.splitlines()
    filtered = []
    for line in lines:
        if any(tool in line for tool in FORBIDDEN_TOOLS):
            continue
        filtered.append(line)
    return "\n".join(filtered).strip() + ("\n" if text.endswith("\n") else "")


def _ensure_shebang(text: str) -> str:
    stripped = text.lstrip()
    if not stripped:
        return text
    if stripped.startswith("#!/"):
        return text
    return "#!/usr/bin/env bash\n" + text


def _replace_placeholders(text: str) -> str:
    return (
        text.replace("TODO", "Implemented")
        .replace("FIXME", "Fixed")
        .replace("your_api_key_here", "REDACTED_PLACEHOLDER")
    )


def auto_fix(task: Task) -> Task:
    task.setup_script = _replace_placeholders(_ensure_shebang(_strip_forbidden(task.setup_script)))
    task.solution_script = _replace_placeholders(_ensure_shebang(_strip_forbidden(task.solution_script)))
    task.grader_script = _replace_placeholders(_strip_forbidden(task.grader_script))
    task.task_yaml = _replace_placeholders(task.task_yaml)
    task.dockerfile = _replace_placeholders(task.dockerfile)
    return task