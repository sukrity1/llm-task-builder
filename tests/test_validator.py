from llm_task_builder.models import Task
from llm_task_builder.validator import validate_task
from llm_task_builder.fixer import auto_fix


def test_validator_flags_forbidden_tool():
    task = Task(
        setup_script="#!/usr/bin/env bash\necho hi | grep x",
        solution_script="#!/usr/bin/env bash\necho ok",
        grader_script="print('x')",
        task_yaml="name: t",
        dockerfile="FROM python:3.11-slim",
    )
    issues = validate_task(task)
    assert any("grep" in i for i in issues)


def test_auto_fix_removes_forbidden_tool():
    task = Task(
        setup_script="echo hi | grep x",
        solution_script="echo ok",
        grader_script="print('x')",
        task_yaml="name: t",
        dockerfile="FROM python:3.11-slim",
    )
    fixed = auto_fix(task)
    assert "grep" not in fixed.setup_script
    assert fixed.setup_script.startswith("#!/usr/bin/env bash")


def test_validator_flags_docker_latest():
    task = Task(
        setup_script="#!/usr/bin/env bash\necho ok",
        solution_script="#!/usr/bin/env bash\necho ok",
        grader_script="print('x')",
        task_yaml="name: t",
        dockerfile="FROM python:latest",
    )
    issues = validate_task(task)
    assert any("latest" in i for i in issues)