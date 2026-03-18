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
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
cp .env.example .env
# set OPENROUTER_API_KEY in .env
llm-task-builder --validate-only --from-json tests/fixtures/sample_valid_output.json