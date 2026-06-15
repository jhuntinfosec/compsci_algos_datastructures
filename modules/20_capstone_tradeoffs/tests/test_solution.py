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
    spec = importlib.util.spec_from_file_location("20_capstone_tradeoffs_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_tradeoffs(solution):
    assert solution.recommend_structure({"prefix_queries": True}) == "trie"
    assert solution.recommend_structure({"approximate_membership": True}) == "bloom_filter"
    assert solution.recommend_structure({}) == "hash_table"
    assert solution.amortized_append_cost(4, [4]) == 2
