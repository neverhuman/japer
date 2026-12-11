"""E-1 (Day-0 Multi-Class Cheapest-Tier Routing Pilot) frozen sealed benchmark suite."""

from .evaluator import evaluate_candidate, evaluate_candidate_detailed
from .suite import (
    TASK_CLASSES,
    TASKS,
    TASKS_BY_ID,
    get_task,
    get_tasks_by_class,
    get_worker_task,
    suite_sha256,
)

__all__ = [
    "TASK_CLASSES",
    "TASKS",
    "TASKS_BY_ID",
    "evaluate_candidate",
    "evaluate_candidate_detailed",
    "get_task",
    "get_tasks_by_class",
    "get_worker_task",
    "suite_sha256",
]
