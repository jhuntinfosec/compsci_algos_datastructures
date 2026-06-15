# ruff: noqa: F401
"""Student exercises for Bloom Filters.

Fill in the TODO bodies, then run this module's tests with:
MODULE_UNDER_TEST=exercise_impl uv run pytest <this-module>/tests
"""

class BloomFilter:

    def __init__(self, size=32, hash_count=3):
        """TODO: implement __init__. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement __init__')

    def _indexes(self, item):
        """TODO: implement _indexes. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement _indexes')

    def add(self, item):
        """TODO: implement add. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement add')

    def might_contain(self, item):
        """TODO: implement might_contain. Check solution_impl.py after trying it yourself."""
        raise NotImplementedError('TODO: implement might_contain')

def false_positive_possible():
    """TODO: implement false_positive_possible. Check solution_impl.py after trying it yourself."""
    raise NotImplementedError('TODO: implement false_positive_possible')
