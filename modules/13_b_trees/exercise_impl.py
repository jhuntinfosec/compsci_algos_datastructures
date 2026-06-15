# ruff: noqa: F401
"""Student exercises for B-Trees.

Fill in the TODO bodies, then run this module's tests with:
MODULE_UNDER_TEST=exercise_impl uv run pytest <this-module>/tests
"""

from dataclasses import dataclass, field

@dataclass
class BTreeNode:
    leaf: bool = True
    keys: list = field(default_factory=list)
    children: list = field(default_factory=list)

def split_full_node(keys):
    """TODO: implement split_full_node. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement split_full_node')

def search_node(keys, target):
    """TODO: implement search_node. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement search_node')

def btree_contains(root, target):
    """TODO: implement btree_contains. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement btree_contains')

class BTree:

    def __init__(self, minimum_degree=2):
        """TODO: implement __init__. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement __init__')

    def contains(self, key):
        """TODO: implement contains. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement contains')

    def _contains(self, node, key):
        """TODO: implement _contains. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement _contains')

    def insert(self, key):
        """TODO: implement insert. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement insert')

    def _split_child(self, parent, child_index):
        """TODO: implement _split_child. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement _split_child')

    def _insert_non_full(self, node, key):
        """TODO: implement _insert_non_full. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement _insert_non_full')

    def traverse(self):
        """TODO: implement traverse. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement traverse')

    def _traverse(self, node):
        """TODO: implement _traverse. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement _traverse')
