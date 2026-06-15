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
    spec = importlib.util.spec_from_file_location("16_graphs_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_graphs(solution):
    assert solution.bfs({"a": ["b", "c"], "b": ["d"]}, "a") == ["a", "b", "c", "d"]
    assert solution.dfs({"a": ["b", "c"], "b": ["d"]}, "a") == ["a", "b", "d", "c"]
    weighted = {"a": [("b", 2), ("c", 5)], "b": [("c", 1)]}
    assert solution.dijkstra(weighted, "a") == {"a": 0, "b": 2, "c": 3}
    undirected = {
        "a": [("b", 1), ("c", 4)],
        "b": [("a", 1), ("c", 2)],
        "c": [("a", 4), ("b", 2)],
    }
    assert solution.prim_mst(undirected, "a")[0] == 3
    assert solution.topological_sort({"plan": ["build"], "build": ["test"], "test": []}) == ["plan", "build", "test"]
