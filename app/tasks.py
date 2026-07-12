"""TinyTasks — a minimal in-memory task list API.

Deliberately small so a PR-Factory-style agent pipeline can read one GitHub
issue, understand the bug, patch this single file, and pass the tests in
tests/test_tasks.py within a few minutes.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    priority: int = 0


class TaskStore:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, title: str, priority: int = 0) -> Task:
        # BUG (issue #1): does not reject an empty/whitespace-only title.
        # A blank task should never be creatable — add validation that
        # raises ValueError("title is required") for "" or "   ".
        task = Task(id=self._next_id, title=title, priority=priority)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def complete(self, task_id: int) -> Task:
        task = self._tasks[task_id]
        task.done = True
        return task

    def list_sorted_by_priority(self) -> list[Task]:
        # BUG (issue #2): sorts ascending, so priority 0 (lowest) shows
        # first. Callers expect HIGHEST priority first.
        return sorted(self._tasks.values(), key=lambda t: t.priority)

    def pending_count(self) -> int:
        # BUG (issue #3): counts ALL tasks, not just the ones that are
        # not yet done. Should only count tasks where done is False.
        return sum(1 for task in self._tasks.values() if not task.done)
