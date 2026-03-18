# llm-task-builder v3.2 (harden-for-submission)

A hardened Python platform for generating structured task bundles using an LLM,
validating them, auto-fixing common issues, applying difficulty hardening, and
archiving outputs with optional RAG memory.

## Features
- Installable CLI (`llm-task-builder`)
- Strict JSON schema parsing
- Retry loop for generation
- Validation → auto-fix → revalidation
- Difficulty validation + hardening
- Offline validation from fixture JSON
- Persistent RAG store with FAISS-free fallback
- Task archive + generation history
- Structured JSONL event logs
- Custom output directory support
- CI-ready test suite

## Quick start

```bash
# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate

# Install package + dev dependencies
python -m pip install -e '.[dev]'

# Confirm CLI is installed
which llm-task-builder

# Configure environment
cp .env.example .env
# then set OPENROUTER_API_KEY in .env

# Validate the sample fixture without writing files
llm-task-builder --validate-only --from-json tests/fixtures/sample_valid_output.json

# Run tests
python -m pytest -q

# Generate a real output bundle (writes files)
# Expected files:
#   setup.sh
#   solution.sh
#   grader.py
#   task.yaml
#   Dockerfile
llm-task-builder --from-json tests/fixtures/sample_valid_output.json --no-rag --output-dir ./artifacts/run1

# Inspect generated files
ls -la ./artifacts/run1