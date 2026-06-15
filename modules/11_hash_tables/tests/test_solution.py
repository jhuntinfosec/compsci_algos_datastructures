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
    spec = importlib.util.spec_from_file_location("11_hash_tables_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_hash_table(solution):
    table = solution.HashTable(capacity=4)
    table.set("a", 1)
    table.set("b", 2)
    table.set("c", 3)
    assert table.capacity() == 4
    table.set("d", 4)
    assert table.capacity() == 8
    assert table.get("a") == 1
    assert table.get("d") == 4
    assert table.contains("b") is True
    assert table.get("missing", 99) == 99
