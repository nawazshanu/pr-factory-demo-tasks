import pytest

from app.tasks import TaskStore


def test_add_rejects_empty_title():
    store = TaskStore()
    with pytest.raises(ValueError):
        store.add("")
    with pytest.raises(ValueError):
        store.add("   ")


def test_add_accepts_real_title():
    store = TaskStore()
    task = store.add("Write demo issues")
    assert task.title == "Write demo issues"


def test_list_sorted_by_priority_highest_first():
    store = TaskStore()
    store.add("low", priority=1)
    store.add("high", priority=9)
    store.add("mid", priority=5)
    ordered = store.list_sorted_by_priority()
    assert [t.title for t in ordered] == ["high", "mid", "low"]


def test_pending_count_excludes_done_tasks():
    store = TaskStore()
    a = store.add("a")
    store.add("b")
    store.complete(a.id)
    assert store.pending_count() == 1
