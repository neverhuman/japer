"""Frozen, pre-registered 30-task, 5-class sealed benchmark suite for E-1.

Classes (6 tasks each, E1-01 .. E1-30):
  - bugfix         (E1-01 .. E1-06)
  - parser_edge    (E1-07 .. E1-12)
  - refactor       (E1-13 .. E1-18)
  - test_authoring (E1-19 .. E1-24)
  - data_transform (E1-25 .. E1-30)
"""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from types import ModuleType

TASK_CLASSES: tuple[str, ...] = (
    "bugfix",
    "parser_edge",
    "refactor",
    "test_authoring",
    "data_transform",
)

REQUIRED_TASK_KEYS: tuple[str, ...] = (
    "task_id",
    "task_class",
    "title",
    "prompt",
    "starter_code",
    "reference_solution",
    "sealed_test_code",
)

WORKER_VISIBLE_KEYS: tuple[str, ...] = (
    "task_id",
    "task_class",
    "title",
    "prompt",
    "starter_code",
)


def _load_sibling_module(mod_name: str) -> ModuleType:
    """Load a sibling task module regardless of package vs direct-path import style."""
    if __package__:
        full_name = f"{__package__}.{mod_name}"
        if full_name in sys.modules:
            return sys.modules[full_name]
        return __import__(full_name, fromlist=["*"])

    if mod_name in sys.modules:
        return sys.modules[mod_name]

    path = Path(__file__).resolve().parent / f"{mod_name}.py"
    spec = importlib.util.spec_from_file_location(mod_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load sibling module {mod_name!r} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module


_BUGFIX_MOD = _load_sibling_module("_tasks_bugfix")
_PARSER_MOD = _load_sibling_module("_tasks_parser_edge")
_REFACTOR_MOD = _load_sibling_module("_tasks_refactor")
_TEST_AUTHORING_MOD = _load_sibling_module("_tasks_test_authoring")
_DATA_TRANSFORM_MOD = _load_sibling_module("_tasks_data_transform")

TASKS: list[dict] = [
    *_BUGFIX_MOD.BUGFIX_TASKS,
    *_PARSER_MOD.PARSER_EDGE_TASKS,
    *_REFACTOR_MOD.REFACTOR_TASKS,
    *_TEST_AUTHORING_MOD.TEST_AUTHORING_TASKS,
    *_DATA_TRANSFORM_MOD.DATA_TRANSFORM_TASKS,
]

TASKS_BY_ID: dict[str, dict] = {task["task_id"]: task for task in TASKS}


def _validate_registry() -> None:
    expected_ids = [f"E1-{i:02d}" for i in range(1, 31)]
    actual_ids = [t["task_id"] for t in TASKS]
    if actual_ids != expected_ids:
        raise RuntimeError(f"Task IDs mismatch: expected {expected_ids}, got {actual_ids}")
    class_counts = {cls: 0 for cls in TASK_CLASSES}
    for task in TASKS:
        for key in REQUIRED_TASK_KEYS:
            if key not in task or not isinstance(task[key], str) or not task[key].strip():
                raise RuntimeError(f"Task {task.get('task_id')} missing non-empty key {key!r}")
        cls = task["task_class"]
        if cls not in class_counts:
            raise RuntimeError(f"Task {task['task_id']} has unknown task_class {cls!r}")
        class_counts[cls] += 1
        if cls == "test_authoring":
            mutants = task.get("mutants")
            if not isinstance(mutants, list) or len(mutants) != 3:
                raise RuntimeError(f"Task {task['task_id']} must define exactly 3 seeded mutants")
    if any(count != 6 for count in class_counts.values()):
        raise RuntimeError(f"Expected 6 tasks per class, got {class_counts}")


_validate_registry()


def get_task(task_id: str) -> dict:
    """Return a deep copy of the full task dictionary (including sealed oracle fields)."""
    if task_id not in TASKS_BY_ID:
        raise KeyError(f"Unknown E-1 task_id: {task_id!r}")
    return copy.deepcopy(TASKS_BY_ID[task_id])


def get_tasks_by_class(task_class: str) -> list[dict]:
    """Return deep copies of all 6 tasks belonging to `task_class`."""
    if task_class not in TASK_CLASSES:
        raise ValueError(f"Unknown task_class: {task_class!r}")
    return [copy.deepcopy(t) for t in TASKS if t["task_class"] == task_class]


def get_worker_task(task_id: str) -> dict:
    """Return ONLY worker-visible fields (stripping reference_solution, sealed_test_code, mutants)."""
    task = TASKS_BY_ID[task_id]
    return {k: task[k] for k in WORKER_VISIBLE_KEYS}


def suite_sha256() -> str:
    """Deterministic SHA-256 fingerprint of the frozen 30-task benchmark suite."""
    canonical = json.dumps(TASKS, sort_keys=True, ensure_ascii=True).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()
