# TinyTasks

A deliberately tiny in-memory task-list library, built as a demo target for
**PR Factory** (Hermes Buildathon, AI as Agency track).

## Purpose

This repo exists to be fixed live on stage. It ships with three seeded,
failing tests and three matching GitHub issues (#1, #2, #3), each describing
one bug in `app/tasks.py`. Each bug is scoped to a few lines so an agent
pipeline can plan, patch, and pass tests within a couple of minutes.

## Run tests

```bash
pip install pytest
pytest -v
```

Expect 3 of 4 tests to fail until the corresponding issue is fixed.
