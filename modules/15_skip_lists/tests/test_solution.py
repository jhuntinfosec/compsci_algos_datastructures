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
    spec = importlib.util.spec_from_file_location("15_skip_lists_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_skip_list_helpers(solution):
    class FakeRng:
        def __init__(self):
            self.values = iter([0.1, 0.1, 0.9])
        def random(self):
            return next(self.values)
    class StableRng:
        def random(self):
            return 0.9
    assert solution.random_level(rng=FakeRng()) == 3
    assert solution.skip_search([[1, 2, 3], [2]], 2) is True
    assert solution.bottom_level([3, 1, 2]) == [1, 2, 3]
    skip_list = solution.SkipList(max_level=4, rng=StableRng())
    assert skip_list.insert(3) is True
    assert skip_list.insert(1) is True
    assert skip_list.insert(2) is True
    assert skip_list.contains(2) is True
    assert skip_list.delete(2) is True
    assert skip_list.contains(2) is False
    assert skip_list.to_list() == [1, 3]
