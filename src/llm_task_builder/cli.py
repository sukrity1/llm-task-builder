import argparse

from llm_task_builder.pipeline import build_task
from llm_task_builder.utils.logging import get_logger

logger = get_logger(__name__)


def main() -> int:
    parser = argparse.ArgumentParser(description="LLM Task Builder v3.2")
    parser.add_argument("--dry-run", action="store_true", help="Run pipeline without writing output")
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Validate only (usually with --from-json)",
    )
    parser.add_argument(
        "--from-json",
        type=str,
        default=None,
        help="Path to a JSON file matching the task schema",
    )
    parser.add_argument("--no-rag", action="store_true", help="Disable RAG memory")
    parser.add_argument(
        "--output-dir",
        type=str,
        default=None,
        help="Directory to write generated task bundle into",
    )
    args = parser.parse_args()

    task = build_task(
        dry_run=args.dry_run,
        validate_only=args.validate_only,
        from_json=args.from_json,
        no_rag=args.no_rag,
        output_dir=args.output_dir,
    )

    logger.info("Task pipeline completed successfully.")
    logger.info(
        "Task summary: %s chars setup / %s chars solution",
        len(task.setup_script),
        len(task.solution_script),
    )
    return 0