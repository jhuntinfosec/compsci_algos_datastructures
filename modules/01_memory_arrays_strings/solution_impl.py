"""Reference implementation for Memory, Arrays, and Strings."""

def insertion_sort(values):
    """Return a sorted copy using insertion sort."""
    result = list(values)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def reverse_string(text):
    """Return text reversed without mutating the original string."""
    return "".join(text[i] for i in range(len(text) - 1, -1, -1))


def shallow_alias_demo(values):
    """Show that two names can refer to the same list object."""
    alias = values
    alias.append("added-through-alias")
    return values
