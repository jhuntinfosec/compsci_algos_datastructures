# ruff: noqa: F401
"""Student exercises for Skip Lists.

Fill in the TODO bodies, then run this module's tests with:
MODULE_UNDER_TEST=exercise_impl uv run pytest <this-module>/tests
"""

import random

def random_level(probability=0.5, max_level=16, rng=None):
    """TODO: implement random_level. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement random_level')

def skip_search(levels, target):
    """TODO: implement skip_search. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement skip_search')

def bottom_level(values):
    """TODO: implement bottom_level. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement bottom_level')

class SkipNode:

    def __init__(self, value, level):
        """TODO: implement __init__. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement __init__')

class SkipList:

    def __init__(self, probability=0.5, max_level=8, rng=None):
        """TODO: implement __init__. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement __init__')

    def contains(self, value):
        """TODO: implement contains. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement contains')

    def insert(self, value):
        """TODO: implement insert. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement insert')

    def delete(self, value):
        """TODO: implement delete. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement delete')

    def to_list(self):
        """TODO: implement to_list. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement to_list')
