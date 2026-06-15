"""Reference implementation for Recursion and Invariants."""

def factorial(n):
    if n < 0:
        raise ValueError("factorial is undefined for negative values")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def recursive_sum(values, start=0):
    if start >= len(values):
        return 0
    return values[start] + recursive_sum(values, start + 1)


def is_sorted(values):
    for i in range(1, len(values)):
        if values[i - 1] > values[i]:
            return False
    return True
