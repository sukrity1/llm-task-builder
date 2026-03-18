from dataclasses import dataclass


@dataclass
class Task:
    setup_script: str
    solution_script: str
    grader_script: str
    task_yaml: str
    dockerfile: str

    def to_dict(self) -> dict[str, str]:
        return {
            "setup_script": self.setup_script,
            "solution_script": self.solution_script,
            "grader_script": self.grader_script,
            "task_yaml": self.task_yaml,
            "dockerfile": self.dockerfile,
        }