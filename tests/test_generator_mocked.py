import json
from unittest.mock import patch, Mock

from llm_task_builder.generator.generate import generate_task


def test_generate_task_mocked_openrouter():
    payload = {
        "setup_script": "#!/usr/bin/env bash\necho setup\n",
        "solution_script": "#!/usr/bin/env bash\necho solve\n",
        "grader_script": "print('grade')\n",
        "task_yaml": "name: sample-task\n",
        "dockerfile": "FROM python:3.11-slim\n",
    }

    fake_response = Mock()
    fake_response.raise_for_status.return_value = None
    fake_response.json.return_value = {
        "choices": [{"message": {"content": json.dumps(payload)}}]
    }

    with patch("llm_task_builder.generator.generate.OPENROUTER_API_KEY", "test-key"), \
         patch("llm_task_builder.generator.generate.requests.post", return_value=fake_response):
        result = generate_task()

    assert result["setup_script"].startswith("#!/usr/bin/env bash")