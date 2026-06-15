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
    spec = importlib.util.spec_from_file_location("18_greedy_dynamic_programming_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_greedy_dp(solution):
    items = [(60, 10), (100, 20), (120, 30)]
    assert solution.fractional_knapsack(items, 50) == 240.0
    coins = [1, 2, 5]
    assert solution.coin_change(coins, 11) == 3
    assert solution.coin_change([2], 3) == -1
