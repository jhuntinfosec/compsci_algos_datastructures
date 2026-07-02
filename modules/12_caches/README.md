# Caches

## Learning Goals
- Explain cache lookup, LRU eviction, recency updates, and capacity tradeoffs.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/12_caches/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/12_caches/tests`.
6. Run `uv run pytest modules/12_caches/tests` to verify the reference solution.

## Background

## What Problem Does This Solve?

Fetching data -- from disk, from a database, from a network call -- is slow. Recomputing an expensive function twice is wasteful. A cache solves this by remembering recent results, so a repeated request can be answered instantly instead of redone from scratch. But memory isn't infinite, so a cache needs an eviction policy: when it's full and something new needs to go in, what gets thrown out? **Least Recently Used (LRU)** is one answer: throw out whatever hasn't been touched in the longest time, on the theory that data accessed recently is likely to be accessed again soon (temporal locality).

## Core Idea

`LRUCache` is built directly on `collections.OrderedDict`, which is itself a hash table (`11_hash_tables`) plus a doubly linked list tracking insertion/access order -- this module doesn't reimplement either piece, it composes them. That combination is exactly what makes LRU efficient: the hash table gives O(1) lookup by key, and the linked list gives O(1) reordering to track recency, without either structure alone being sufficient (a plain hash table has no concept of order; a plain linked list has no O(1) lookup by key). The recency invariant is maintained by two operations: `move_to_end(key)`, called on every `get` and every `put` of an existing key, which slides that key to the "most recently used" end of the ordering; and `popitem(last=False)`, called in `put` only when the cache exceeds `capacity`, which evicts from the *opposite* end -- the least recently used entry. `get` returning `None` for a missing key (rather than raising) mirrors the common "soft miss" contract caches expose to callers.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `get` | O(1) average -- one hash lookup plus one `move_to_end` | O(1) extra |
| `put` | O(1) average -- one hash insert/update, one `move_to_end`, and at most one `popitem` | O(1) extra |
| `keys_oldest_to_newest` | O(n) -- reads out the full ordering | O(n) for the returned list |
| Overall cache | -- | O(capacity) total, bounded by construction |

Every operation's O(1) average cost is inherited directly from `OrderedDict`'s hash table backing -- same average/worst-case caveat as any hash table (`11_hash_tables`): a pathological hash function or adversarial key distribution could in theory degrade this, though Python's dict implementation makes that a non-issue in practice for normal keys.

## Where You'll See This in the Real World

LRU (and its many variants) is one of the most widely deployed caching policies in computing: CPU cache lines, operating system page-replacement algorithms, database buffer pools (e.g., MySQL InnoDB's buffer pool), CDN edge caches, and application-level caches like `functools.lru_cache` in Python's own standard library, which uses this exact strategy to memoize function results.

## Tradeoffs & Alternatives

The direct comparison worth making explicit: `LRUCache` here is essentially `11_hash_tables`'s hash table with a recency-tracking layer bolted on -- the same O(1) average lookup, plus O(1) eviction bookkeeping that a bare hash table has no way to express (a bare hash table has no notion of "oldest" without an auxiliary structure). LRU itself is a heuristic, not optimal -- it can be fooled by scanning access patterns (a one-time sweep through a large dataset evicts everything actually reused soon after), which is why alternatives like LFU (Least Frequently Used, tracking access counts) or ARC (Adaptive Replacement Cache, blending recency and frequency) exist for workloads where LRU's "recency implies future use" assumption breaks down. Capacity is also only one of two reasons real caches drop entries: the other is **freshness**. Production caches usually attach a TTL (time-to-live) to each entry so stale data expires even when there's plenty of room, because the harder problem than "what do I evict?" is "is what I cached still *true*?" -- cache invalidation, famously one of the "two hard things in computer science." Caches that sit in front of writable data face a further policy choice: **write-through** (update the cache and the backing store together -- simple, always consistent, every write pays full price) versus **write-back** (update only the cache and flush later -- fast writes, but now the cache holds the only copy of recent changes, and a crash can lose them). Compared to a Bloom filter (`14_bloom_filters`), which answers "have I possibly seen this before?" with no eviction or value storage at all, a cache like this one actually stores and returns values, at the cost of the bounded memory this eviction policy exists to manage.

## A Bit of History

LRU-style page replacement dates to operating-system virtual memory research in the 1960s, driven by the practical need to decide which memory pages to evict when physical RAM filled up; unlike the B-tree or Bloom filter, LRU doesn't trace to one clean, well-documented founding paper or inventor, so it's fairer to describe it as a policy that emerged from and was refined by mainstream OS research through the 1960s-70s rather than crediting a specific date or person.

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
