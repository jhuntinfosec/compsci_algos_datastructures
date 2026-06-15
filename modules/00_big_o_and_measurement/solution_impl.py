"""Reference implementation for Big O and Measurement."""

def constant_lookup(values, index):
    """Return one item by index."""
    if index < 0 or index >= len(values):
        raise IndexError("index out of range")
    return values[index]


def linear_contains(values, target):
    """Return True if target is present using a linear scan."""
    for value in values:
        if value == target:
            return True
    return False


def count_operations_for_nested_loop(n):
    """Count the body executions of a triangular nested loop."""
    count = 0
    for i in range(n):
        for _ in range(i + 1):
            count += 1
    return count
