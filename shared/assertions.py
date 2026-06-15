def check_equal(actual, expected):
    """Return a small structured result for notebook-friendly checks."""
    return {
        "passed": actual == expected,
        "actual": actual,
        "expected": expected,
    }
