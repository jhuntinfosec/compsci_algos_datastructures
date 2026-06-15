import importlib.util
import os
import sys
from pathlib import Path

import pytest


@pytest.fixture()
def solution():
    target = os.environ.get("MODULE_UNDER_TEST", "solution_impl")
    if target in {"exercise", "student"}:
        target = "exercise_impl"
    if target not in {"solution_impl", "exercise_impl"}:
        raise ValueError("MODULE_UNDER_TEST must be solution_impl or exercise_impl")
    path = Path(__file__).resolve().parents[1] / f"{target}.py"
    spec = importlib.util.spec_from_file_location("08_heaps_priority_queues_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_heap(solution):
    queue = solution.MinPriorityQueue()
    queue.push(2, "later")
    queue.push(1, "first")
    assert queue.update_priority("later", 0) is True
    assert queue.pop() == (0, "later")
    assert queue.pop() == (1, "first")
    assert solution.heapsort([4, 1, 3]) == [1, 3, 4]
    assert solution.is_min_heap([1, 3, 2, 7]) is True
