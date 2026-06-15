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
    spec = importlib.util.spec_from_file_location("09_grids_spatial_search_" + target, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_grid(solution):
    points = [(0, 0), (5, 5), (2, 1)]
    assert solution.nearest_linear(points, (1, 1)) == (2, 1)
    assert solution.grid_cell((5.9, 4.0), 2) == (2, 2)
    grid = solution.build_grid(points, 2)
    assert grid[(0, 0)] == [(0, 0)]
    assert solution.nearest_grid(grid, 2, (1, 1)) == (2, 1)
