from time import perf_counter


def time_call(function, *args, repeats=1, **kwargs):
    """Return the average runtime in seconds for a callable."""
    start = perf_counter()
    result = None
    for _ in range(repeats):
        result = function(*args, **kwargs)
    elapsed = perf_counter() - start
    return result, elapsed / repeats
