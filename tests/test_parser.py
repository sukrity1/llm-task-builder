import json

from llm_task_builder.parser import parse_output


def test_parse_output_valid():
    payload = {
        "setup_script": "#!/usr/bin/env bash\necho setup\n",
        "solution_script": "#!/usr/bin/env bash\necho solve\n",
        "grader_script": "print('grade')\n",
        "task_yaml": "name: sample-task\n",
        "dockerfile": "FROM python:3.11-slim\n",
    }
    parsed = parse_output(json.dumps(payload))
    assert parsed["setup_script"].startswith("#!/usr/bin/env bash")


def test_parse_output_rejects_extra_key():
    payload = {
        "setup_script": "a",
        "solution_script": "b",
        "grader_script": "c",
        "task_yaml": "d",
        "dockerfile": "e",
        "extra": "x",
    }
    try:
        parse_output(json.dumps(payload))
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert "Unexpected extra keys" in str(exc)