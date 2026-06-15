# ruff: noqa: F401
"""Student exercises for Binary Search Trees.

Fill in the TODO bodies, then run this module's tests with:
MODULE_UNDER_TEST=exercise_impl uv run pytest <this-module>/tests
"""

from dataclasses import dataclass

@dataclass
class BSTNode:
    key: int
    left: 'BSTNode | None' = None
    right: 'BSTNode | None' = None

def insert(root, key):
    """TODO: implement insert. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement insert')

def contains(root, key):
    """TODO: implement contains. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement contains')

def inorder(root, acc=None):
    """TODO: implement inorder. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement inorder')
