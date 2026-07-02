# Bloom Filters

## Learning Goals
- Explain compact membership tests, false positives, and tuning.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/14_bloom_filters/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/14_bloom_filters/tests`.
6. Run `uv run pytest modules/14_bloom_filters/tests` to verify the reference solution.

## Background

## What Problem Does This Solve?

Checking "have I seen this before?" against a huge set -- billions of URLs, a password blocklist, every element ever inserted into a distributed cache -- can cost a lot of memory if you store every item exactly, in a hash table (`11_hash_tables`) or otherwise. A Bloom filter solves this by giving up exactness: it answers "definitely not present" or "maybe present," using a fixed, tiny bit array no matter how many items you add, at the cost of occasional false positives (it might say "maybe" for something never actually added) but with the guarantee of **zero false negatives** (if it says "definitely not," that's always correct).

## Core Idea

`BloomFilter` holds a `bits` array of `size` booleans, all initially `False`. `_indexes` is the mechanism that makes this work: for a given item, it generates `hash_count` different bit positions by hashing the item combined with `hash_count` different seeds (`hash((seed, text)) % self.size`) -- this simulates having several independent hash functions using Python's single built-in `hash`. `add` sets all `hash_count` of those bit positions to `True`. `might_contain` checks whether *all* of those same positions are `True` using `all(...)` -- if even one bit is `False`, the item was definitely never added (that bit could only be `False` if nothing ever set it). But if all bits happen to be `True` -- possibly because *other* items' hashes happened to collide on the same positions -- `might_contain` returns `True` even for an item never added. That's the false positive, and it's structurally unavoidable, which is exactly what `false_positive_possible` documents.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `add` | O(k), k = `hash_count` -- fixed number of hash computations and bit writes | O(1) extra (mutates the existing array) |
| `might_contain` | O(k), short-circuits via `all()` on the first `False` bit found | O(1) extra |
| Overall filter | -- | O(m), m = `size` -- fixed at construction, independent of how many items are added |

The headline property is that space is **fixed at O(m) regardless of n** (the number of items added) -- unlike a hash table, which grows with the number of entries, a Bloom filter's memory footprint never changes after construction. The tradeoff is that the false-positive rate rises as more items are packed into that fixed space: for `size` m, `hash_count` k, and n items added, the expected false-positive rate is approximately `(1 - e^(-kn/m))^k`. This is why `hash_count` matters for correctness-of-behavior, not just speed: too few hash functions and unrelated items collide easily; too many and every `add` sets more bits per item, filling up the array faster and *also* raising the false-positive rate. Those two pressures balance at exactly `k = (m/n) * ln(2)` -- not a rule of thumb but the value calculus gives for minimizing that false-positive expression, at which point about half the bits are set and the rate simplifies to roughly `0.6185^(m/n)`. This fixed-parameter implementation leaves choosing `hash_count` to the caller rather than computing it automatically -- and note the formula depends on the n you *expect*: keep adding past the design n and the false-positive rate climbs steadily toward useless (a saturated filter with every bit set answers "maybe" to everything, while still never producing a false negative).

## Where You'll See This in the Real World

Google Chrome historically used a Bloom filter to check URLs against a local list of known-malicious sites before making a network request, only querying the full remote list on a "maybe" hit. Databases like Cassandra, HBase, and Bigtable use Bloom filters to avoid unnecessary disk reads -- checking a filter first to see if a key *might* be in a given on-disk file before actually reading it. Bitcoin's original lightweight ("SPV") clients used Bloom filters to let a node request only potentially-relevant transactions from peers without revealing exactly which addresses it cared about. Medium and Akamai have both written about using Bloom filters to avoid recommending already-seen content.

## Tradeoffs & Alternatives

Compared to a hash table (`11_hash_tables`) or a `set`, a Bloom filter trades away three things: exactness (false positives are possible), retrieval (it can only answer membership, never give you the original item or an associated value), and **deletion** -- you cannot remove an item, because clearing its bits might also clear bits that other items share, silently creating false negatives and breaking the one guarantee the structure lives on. (The standard workaround, the counting Bloom filter, replaces each bit with a small counter that increments on add and decrements on remove, buying deletion at several times the memory cost.) In exchange you get a dramatic space reduction that doesn't scale with n. Compared to `12_caches`'s `LRUCache`, which stores actual key-value pairs and evicts to stay bounded, a Bloom filter never stores the items at all -- just a shared bit pattern -- so it can represent membership in a far larger set using far less memory, but only ever answers yes/no, never "what was the value." If you need zero false positives, a Bloom filter is simply the wrong tool -- reach for an exact structure and accept the larger memory cost.

## A Bit of History

The Bloom filter is named for Burton Howard Bloom, who introduced it in a 1970 paper, "Space/Time Trade-offs in Hash Coding with Allowable Errors," written while working in industry rather than academia. It remained a relatively niche technique for decades before seeing a surge of adoption starting in the late 1990s and 2000s as networking and distributed-systems research found new uses for compact, probabilistic membership tests at internet scale.

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
