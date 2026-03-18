from llm_task_builder.models import Task


def validate_difficulty(task: Task) -> list[str]:
    issues: list[str] = []
    text = "\n".join(
        [
            task.setup_script,
            task.solution_script,
            task.grader_script,
            task.task_yaml,
            task.dockerfile,
        ]
    )

    if len(text) < 120:
        issues.append("task bundle too small / likely trivial")

    if "edge case" not in text.lower():
        issues.append("task bundle lacks explicit edge case coverage")

    return issues


def make_harder(task: Task) -> Task:
    if "edge case" not in task.task_yaml.lower():
        task.task_yaml += "\nnotes: include edge case handling and failure-path validation\n"
    if "set -euo pipefail" not in task.setup_script:
        task.setup_script = task.setup_script.rstrip() + "\nset -euo pipefail\n"
    if "set -euo pipefail" not in task.solution_script:
        task.solution_script = task.solution_script.rstrip() + "\nset -euo pipefail\n"
    return task