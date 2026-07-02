# Hash Tables

## Learning Goals
- Explain hashing, collisions, chaining, probing, load factor, and resizing.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/11_hash_tables/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/11_hash_tables/tests`.
6. Run `uv run pytest modules/11_hash_tables/tests` to verify the reference solution.

## Background

## What Problem Does This Solve?

Arrays give you O(1) access -- but only by numeric index. Real-world lookups are usually by name: a username, a filename, a product SKU. You want that same O(1) access, but keyed by arbitrary data. A hash table solves this by converting a key into an array index using a hash function, so "look up by key" becomes "look up by index" again. The alternative -- scanning a list of (key, value) pairs for a match -- is the linear search from `02_binary_search`, and it's the thing this structure exists to avoid.

## Core Idea

`hash(key) % capacity` maps any key to one of a fixed number of buckets. Because different keys can land in the same bucket (a collision), each bucket in this implementation is a small list of `(key, value)` pairs -- this strategy is called **separate chaining**. `set` and `get` scan only the one bucket the key hashes to, not the whole table, which is what keeps lookups fast on average. The other essential piece is the **load factor** (`size / capacity`): as more items get packed into the same number of buckets, chains get longer and performance degrades toward linear search. This implementation tracks that ratio and, once it crosses `load_factor_threshold` (0.75 by default), calls `_resize` to double the bucket count and rehash every existing entry into the new, larger table. That's the mechanism that keeps average chain length -- and therefore average lookup cost -- roughly constant as the table grows.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `get` / `set` / `contains` | O(1) average, O(n) worst case (all keys collide into one bucket) | O(1) per call |
| `_resize` | O(n) -- rehashes every entry into new buckets | O(n) extra during the copy |
| Overall table | -- | O(n) total for n entries |

The worst case for `get`/`set` is not just theoretical: it happens if the hash function distributes keys poorly (or an adversary crafts keys that all collide -- a real denial-of-service vector, which is why Python randomizes string hashing by default via `PYTHONHASHSEED`). That's what "a good hash function" means concretely: it spreads real-world keys uniformly across buckets, and small changes to a key (one character, one bit) produce wildly different hash values, so similar keys don't cluster into the same chains. The O(n) `_resize` cost is paid rarely -- it doubles capacity, so the total rehashing work across n inserts sums to O(n), making each individual `set` call **amortized** O(1) even though occasional calls are expensive. This is the same amortized-doubling idea used by Python's own `list.append`.

## Where You'll See This in the Real World

Python's `dict` and `set`, Java's `HashMap`, and JavaScript objects/`Map` are all hash tables under the hood (using open addressing rather than chaining in some cases, but the same hash-and-bucket idea). Database systems use hash indexes for equality lookups. Compilers use hash tables for symbol tables (mapping variable names to their storage location). Caches (see `12_caches`) are built on top of a hash table to get O(1) key lookup, with an extra layer of eviction bookkeeping.

## Tradeoffs & Alternatives

A hash table trades away order: iterating a hash table gives you no useful sequence, whereas a binary search tree (`06_binary_search_trees`) keeps keys sorted and supports range queries ("everything between A and M") that a hash table cannot answer without a full scan. B-trees (`13_b_trees`) make the same ordered-vs-hashed tradeoff at a larger scale -- that's exactly why database primary indexes are usually B-trees, not hash tables, when range queries matter. Compared to open-addressing hash tables (which store colliding entries in *other* slots in the same array instead of a side list), chaining like this implementation degrades more gracefully under high load factor and is simpler to implement correctly, at the cost of the extra list-node memory overhead per bucket. Open addressing has its own design axis: *where* to put a colliding entry. The simplest rule, linear probing, just tries the next slot, then the next -- fast and cache-friendly, but occupied slots tend to snowball into long contiguous runs ("primary clustering") that every nearby key must then walk. Quadratic probing and double hashing (using a second hash function to pick the step size) spread probes out to break up those clusters, at the cost of worse cache behavior per probe. CPython's own `dict` uses open addressing with a perturbation-based probe sequence for exactly this reason.

## A Bit of History

The general idea of hashing -- using a computed digest of a key to locate data quickly -- traces back to internal IBM research in the 1950s on associative memory and information retrieval, well before hash tables were common in mainstream programming languages. Precise attribution for "who invented the hash table" is genuinely disputed across textbooks, so it's fairer to say the technique matured gradually through the 1950s-60s rather than crediting a single inventor and date. Separate chaining and open addressing, the two main collision-resolution strategies, were both well-established by the time Donald Knuth's *The Art of Computer Programming, Volume 3* (1973) gave hashing its classic, thorough treatment.

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
