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
    spec = importlib.util.spec_from_file_location("05_stacks_and_queues_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_stack_queue_and_bfs(solution):
    stack = solution.Stack()
    stack.push(1)
    stack.push(2)
    assert stack.pop() == 2
    queue = solution.Queue()
    queue.enqueue("a")
    queue.enqueue("b")
    assert queue.dequeue() == "a"
    graph = {"a": ["b", "c"], "b": ["d"]}
    assert solution.breadth_first_order(graph, "a") == ["a", "b", "c", "d"]
    assert solution.depth_first_order(graph, "a") == ["a", "b", "d", "c"]
