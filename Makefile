
---

## `Makefile`
```makefile
.PHONY: install dev test lint typecheck run dryrun validate sample package

install:
	pip install -e .

dev:
	pip install -e .[dev]

test:
	pytest -q

lint:
	ruff check .

typecheck:
	mypy src

run:
	llm-task-builder

dryrun:
	llm-task-builder --dry-run

validate:
	llm-task-builder --validate-only --from-json tests/fixtures/sample_valid_output.json

sample:
	python main.py --validate-only --from-json tests/fixtures/sample_valid_output.json

package:
	cd .. && zip -r llm-task-builder-v3.2-harden-for-submission.zip llm-task-builder-v3.2