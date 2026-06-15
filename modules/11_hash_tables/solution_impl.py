"""Reference implementation for Hash Tables."""

class HashTable:
    def __init__(self, capacity=8, load_factor_threshold=0.75):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0
        self._load_factor_threshold = load_factor_threshold

    def _bucket(self, key, buckets=None):
        if buckets is None:
            buckets = self._buckets
        return buckets[hash(key) % len(buckets)]

    def set(self, key, value):
        bucket = self._bucket(key)
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > self._load_factor_threshold:
            self._resize(len(self._buckets) * 2)

    def get(self, key, default=None):
        for existing_key, value in self._bucket(key):
            if existing_key == key:
                return value
        return default

    def contains(self, key):
        marker = object()
        return self.get(key, marker) is not marker

    def _resize(self, new_capacity):
        new_buckets = [[] for _ in range(new_capacity)]
        for bucket in self._buckets:
            for key, value in bucket:
                new_bucket = self._bucket(key, new_buckets)
                new_bucket.append((key, value))
        self._buckets = new_buckets

    def capacity(self):
        return len(self._buckets)
