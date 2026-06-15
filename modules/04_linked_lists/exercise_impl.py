# ruff: noqa: F401
"""Student exercises for Linked Lists.

Fill in the TODO bodies, then run this module's tests with:
MODULE_UNDER_TEST=exercise_impl uv run pytest <this-module>/tests
"""

from dataclasses import dataclass

@dataclass
class Node:
    value: object
    next: 'Node | None' = None

class LinkedList:

    def __init__(self):
        """TODO: implement __init__. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement __init__')

    def prepend(self, value):
        """TODO: implement prepend. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement prepend')

    def append(self, value):
        """TODO: implement append. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement append')

    def delete(self, value):
        """TODO: implement delete. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement delete')

    def to_list(self):
        """TODO: implement to_list. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement to_list')
