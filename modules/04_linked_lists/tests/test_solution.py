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
    spec = importlib.util.spec_from_file_location("04_linked_lists_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_linked_list(solution):
    items = solution.LinkedList()
    items.append("b")
    items.prepend("a")
    items.append("c")
    assert items.to_list() == ["a", "b", "c"]
    assert items.delete("b") is True
    assert items.delete("x") is False
    assert items.to_list() == ["a", "c"]
