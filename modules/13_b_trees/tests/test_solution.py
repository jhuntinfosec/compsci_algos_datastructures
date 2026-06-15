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
    spec = importlib.util.spec_from_file_location("13_b_trees_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_btree_helpers(solution):
    promoted, left, right = solution.split_full_node([3, 1, 2])
    assert (promoted, left, right) == (2, [1], [3])
    assert solution.search_node([10, 20, 30], 25) == 2
    root = {"keys": [10], "children": [{"keys": [5]}, {"keys": [20]}]}
    assert solution.btree_contains(root, 20) is True
    tree = solution.BTree(minimum_degree=2)
    for key in [10, 20, 5, 6, 12, 30, 7, 17]:
        tree.insert(key)
    assert tree.contains(6) is True
    assert tree.contains(99) is False
    assert tree.traverse() == [5, 6, 7, 10, 12, 17, 20, 30]
