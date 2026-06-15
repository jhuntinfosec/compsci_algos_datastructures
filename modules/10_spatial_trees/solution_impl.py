"""Reference implementation for Spatial Trees."""

from math import dist


def kd_tree(points, depth=0):
    if not points:
        return None
    axis = depth % len(points[0])
    ordered = sorted(points, key=lambda point: point[axis])
    mid = len(ordered) // 2
    return {
        "point": ordered[mid],
        "axis": axis,
        "left": kd_tree(ordered[:mid], depth + 1),
        "right": kd_tree(ordered[mid + 1 :], depth + 1),
    }


def nearest_in_tree(tree, query, best=None):
    if tree is None:
        return best
    point = tree["point"]
    if best is None or dist(point, query) < dist(best, query):
        best = point
    axis = tree["axis"]
    first, second = ("left", "right") if query[axis] < point[axis] else ("right", "left")
    best = nearest_in_tree(tree[first], query, best)
    if abs(query[axis] - point[axis]) < dist(best, query):
        best = nearest_in_tree(tree[second], query, best)
    return best
