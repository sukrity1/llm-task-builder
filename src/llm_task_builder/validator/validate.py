from llm_task_builder.models import Task

FORBIDDEN_TOOLS = ["grep", "sed", "awk", "cut"]
PLACEHOLDERS = ["TODO", "FIXME", "your_api_key_here"]


def _check_shell_script(name: str, text: str, issues: list[str]) -> None:
    if text.strip() and not text.lstrip().startswith("#!/"):
        issues.append(f"{name} missing shebang")
    for tool in FORBIDDEN_TOOLS:
        if tool in text:
            issues.append(f"{name} contains forbidden tool: {tool}")
    lowered = text.lower()
    if ("curl " in lowered or "wget " in lowered) and "| sh" in lowered:
        issues.append(f"{name} contains suspicious pipe-to-shell pattern")


def _check_placeholders(name: str, text: str, issues: list[str]) -> None:
    for ph in PLACEHOLDERS:
        if ph in text:
            issues.append(f"{name} contains placeholder: {ph}")


def _check_dockerfile(text: str, issues: list[str]) -> None:
    stripped = text.strip()
    if not stripped:
        issues.append("dockerfile is empty")
        return
    upper = stripped.upper()
    if "FROM " not in upper:
        issues.append("dockerfile missing FROM instruction")
    if "latest" in stripped:
        issues.append("dockerfile uses floating tag 'latest' (prefer pinned tag)")
    if "ADD " in upper:
        issues.append("dockerfile uses ADD (prefer COPY unless necessary)")
    _check_placeholders("dockerfile", text, issues)


def validate_task(task: Task) -> list[str]:
    issues: list[str] = []

    _check_shell_script("setup_script", task.setup_script, issues)
    _check_shell_script("solution_script", task.solution_script, issues)

    for tool in FORBIDDEN_TOOLS:
        if tool in task.grader_script:
            issues.append(f"grader_script contains forbidden tool: {tool}")

    _check_placeholders("setup_script", task.setup_script, issues)
    _check_placeholders("solution_script", task.solution_script, issues)
    _check_placeholders("grader_script", task.grader_script, issues)
    _check_placeholders("task_yaml", task.task_yaml, issues)

    if not task.task_yaml.strip():
        issues.append("task_yaml is empty")

    _check_dockerfile(task.dockerfile, issues)

    return issues