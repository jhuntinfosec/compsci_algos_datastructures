# ruff: noqa: F401
"""Student exercises for Hash Tables.

Fill in the TODO bodies, then run this module's tests with:
MODULE_UNDER_TEST=exercise_impl uv run pytest <this-module>/tests
"""

class HashTable:

    def __init__(self, capacity=8, load_factor_threshold=0.75):
        """TODO: implement __init__. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement __init__')

    def _bucket(self, key, buckets=None):
        """TODO: implement _bucket. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement _bucket')

    def set(self, key, value):
        """TODO: implement set. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement set')

    def get(self, key, default=None):
        """TODO: implement get. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement get')

    def contains(self, key):
        """TODO: implement contains. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement contains')

    def _resize(self, new_capacity):
        """TODO: implement _resize. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement _resize')

    def capacity(self):
        """TODO: implement capacity. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement capacity')
