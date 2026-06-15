"""Reference implementation for Bloom Filters."""

class BloomFilter:
    def __init__(self, size=32, hash_count=3):
        self.size = size
        self.hash_count = hash_count
        self.bits = [False] * size

    def _indexes(self, item):
        text = str(item)
        for seed in range(self.hash_count):
            yield hash((seed, text)) % self.size

    def add(self, item):
        for index in self._indexes(item):
            self.bits[index] = True

    def might_contain(self, item):
        return all(self.bits[index] for index in self._indexes(item))


def false_positive_possible():
    return True
