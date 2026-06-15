"""Reference implementation for Skip Lists."""

import random


def random_level(probability=0.5, max_level=16, rng=None):
    rng = rng or random
    level = 1
    while level < max_level and rng.random() < probability:
        level += 1
    return level


def skip_search(levels, target):
    for level in reversed(levels):
        for value in level:
            if value == target:
                return True
            if value > target:
                break
    return False


def bottom_level(values):
    return sorted(values)


class SkipNode:
    def __init__(self, value, level):
        self.value = value
        self.forward = [None] * level


class SkipList:
    def __init__(self, probability=0.5, max_level=8, rng=None):
        self.probability = probability
        self.max_level = max_level
        self.rng = rng or random
        self.level = 1
        self.head = SkipNode(None, max_level)

    def contains(self, value):
        current = self.head
        for level in range(self.level - 1, -1, -1):
            while current.forward[level] and current.forward[level].value < value:
                current = current.forward[level]
        current = current.forward[0]
        return current is not None and current.value == value

    def insert(self, value):
        update = [None] * self.max_level
        current = self.head
        for level in range(self.level - 1, -1, -1):
            while current.forward[level] and current.forward[level].value < value:
                current = current.forward[level]
            update[level] = current
        current = current.forward[0]
        if current is not None and current.value == value:
            return False
        node_level = random_level(self.probability, self.max_level, self.rng)
        if node_level > self.level:
            for level in range(self.level, node_level):
                update[level] = self.head
            self.level = node_level
        node = SkipNode(value, node_level)
        for level in range(node_level):
            node.forward[level] = update[level].forward[level]
            update[level].forward[level] = node
        return True

    def delete(self, value):
        update = [None] * self.max_level
        current = self.head
        for level in range(self.level - 1, -1, -1):
            while current.forward[level] and current.forward[level].value < value:
                current = current.forward[level]
            update[level] = current
        current = current.forward[0]
        if current is None or current.value != value:
            return False
        for level in range(self.level):
            if update[level].forward[level] is not current:
                continue
            update[level].forward[level] = current.forward[level]
        while self.level > 1 and self.head.forward[self.level - 1] is None:
            self.level -= 1
        return True

    def to_list(self):
        values = []
        current = self.head.forward[0]
        while current is not None:
            values.append(current.value)
            current = current.forward[0]
        return values
