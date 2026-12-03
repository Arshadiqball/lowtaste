"""tasteset — score a model against outputs you already accepted."""
from __future__ import annotations


def accept(store: dict, task_type: str, output: str) -> None:
    if not task_type.strip() or not output.strip():
        raise ValueError("task_type and output required")
    store.setdefault(task_type, [])
    if output not in store[task_type]:
        store[task_type].append(output)


def score(store: dict, task_type: str, output: str) -> float:
    if task_type not in store or not store[task_type]:
        raise KeyError(task_type)
    return 1.0 if output in store[task_type] else 0.0
