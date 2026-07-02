# Capstone: Data Structure Tradeoffs

## Learning Goals
- Explain choosing structures by workload, amortized cost, tuning, and randomness.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/20_capstone_tradeoffs/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/20_capstone_tradeoffs/tests`.
6. Run `uv run pytest modules/20_capstone_tradeoffs/tests` to verify the reference solution.

## Background

## What Problem Does This Solve?

Every module in this curriculum teaches one data structure or algorithm in isolation, each with its own strong points. The real skill this course is building toward isn't memorizing any single structure -- it's the judgment to look at a workload (what operations happen, how often, at what scale, with what constraints) and pick the right tool for it, the same way a carpenter chooses a tool for a job rather than owning one tool and forcing every job to fit it. This capstone module solves a meta-problem: given a description of what a system needs to do, which structure from everything covered so far actually fits?

## Core Idea

`recommend_structure` encodes decision rules as a sequence of workload questions, checked in priority order: does the workload need approximate membership testing at huge scale (`bloom_filter`, see `14_bloom_filters`)? Lots of prefix queries, like autocomplete (`trie`, see `07_tries`)? A bounded capacity with eviction (`lru_cache`, see `12_caches`)? Ordered iteration (`binary_search_tree`, see `06_binary_search_trees`)? If none of those specific needs apply, it falls back to the general-purpose default, a `hash_table` (see `11_hash_tables`). The point isn't that this exact if/elif chain is the final word -- it's a worked example of how to *reason* about the tradeoff space: start from what the workload actually requires, and let that narrow the field, rather than starting from a favorite structure and hoping it fits. `amortized_append_cost` illustrates the companion idea from `11_hash_tables`'s resizing and Python's own `list.append`: individual operations can vary wildly in cost (most are cheap, occasional resizes are expensive), but what matters for planning is the *average* cost per operation over a long sequence -- computed here as total work (`appends + sum(resize_costs)`) divided by the number of appends.

## Complexity

| Function | Time | Space |
|---|---|---|
| `recommend_structure` | O(1) -- a fixed sequence of dictionary lookups and comparisons | O(1) |
| `amortized_append_cost` | O(k), where k is `len(resize_costs)`, from summing the resize cost list | O(1) extra |

Neither function is complex on its own -- the complexity this module is actually teaching lives in the structures it chooses *between*, not in this glue code.

## Where You'll See This in the Real World

This is the daily work of choosing infrastructure: should a lookup service use a hash table (`11_hash_tables`) or a B-tree-backed database index (`13_b_trees`) depending on whether range queries matter? Should a cache layer be a plain hash table or an LRU cache (`12_caches`) when memory is bounded and eviction matters? Should a search feature use a trie (`07_tries`) for prefix matching or a hash table for exact lookups? Should a large-scale deduplication system use a bloom filter (`14_bloom_filters`) to cheaply rule out most non-matches before paying for an expensive exact check? Should a sorted, concurrently-updated index use a skip list (`15_skip_lists`) or a balanced tree (`06_binary_search_trees`)? Every real system design conversation about "what should we use to store/look up X" is this same exercise, just with production constraints (memory budget, latency SLAs, write frequency, team familiarity) layered on top.

## Tradeoffs & Alternatives

The honest lesson of this module is that there usually isn't one "best" structure -- there's a best structure *for a specific workload*, and workloads change. A structure chosen for read-heavy, rarely-updated data (favoring a sorted array with binary search, `02_binary_search`) can become the wrong choice if writes suddenly dominate (favoring a hash table or balanced tree instead). Real workloads also routinely demand *two* things at once -- fast exact lookup *and* ordered iteration, say -- that no single structure on the decision tree provides, and the answer there is usually **composition** rather than compromise: `12_caches`'s LRU cache is exactly that move, a hash table welded to a linked list so each supplies what the other lacks, and a database that keeps both a B-tree index and a hash index over the same table is making the same play at larger scale. And when the decision tree's answer isn't obvious, measure before committing: a back-of-envelope estimate of n often settles the question by itself (at n = 100, everything is fast -- see `02_binary_search` on tiny-input constant factors), and past that, profiling the *actual* mix of operations beats reasoning from the workload you assume you have. Amortized analysis is itself a tradeoff in how you reason about cost: it's the right lens when you care about total throughput over many operations, but it can hide an unacceptable worst-case latency spike on any *individual* operation -- a hash table resize or a dynamic array growth is cheap on average but can be the one slow request a latency-sensitive system can't tolerate, which is why some systems deliberately pre-size structures or use incremental resizing to avoid that spike entirely.

## A Bit of History

Unlike the other modules in this curriculum, this one doesn't trace back to a single named algorithm or a single paper -- it's a synthesis of judgment calls that the field has accumulated gradually as computer science matured from "does an algorithm exist" to "which practical algorithm fits this constraint." Big O notation itself, the shared vocabulary this whole comparison depends on, traces to mathematician Paul Bachmann's late-19th-century notation, later popularized for algorithm analysis by Donald Knuth starting in the late 1960s -- but the discipline of workload-driven structure selection this module teaches is best understood as accumulated engineering practice rather than a single historical milestone.

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
