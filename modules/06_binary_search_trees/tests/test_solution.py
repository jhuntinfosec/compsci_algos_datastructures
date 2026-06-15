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
    spec = importlib.util.spec_from_file_location("06_binary_search_trees_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_bst(solution):
    root = None
    for key in [5, 3, 7, 4]:
        root = solution.insert(root, key)
    assert solution.contains(root, 4) is True
    assert solution.contains(root, 6) is False
    assert solution.inorder(root) == [3, 4, 5, 7]
