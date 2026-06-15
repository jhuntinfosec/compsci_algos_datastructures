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
    spec = importlib.util.spec_from_file_location("19_disjoint_set_union_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_dsu_kruskal(solution):
    dsu = solution.DSU(["a", "b", "c"])
    assert dsu.union("a", "b") is True
    assert dsu.union("a", "b") is False
    assert dsu.find("a") == dsu.find("b")
    assert dsu.find("a") != dsu.find("c")
    
    vertices = ["a", "b", "c", "d"]
    edges = [
        ("a", "b", 1),
        ("b", "c", 3),
        ("a", "c", 4),
        ("c", "d", 2),
    ]
    weight, mst = solution.kruskal_mst(vertices, edges)
    assert weight == 6
    assert len(mst) == 3
