"""marimo notebook for Caches."""

import marimo

__generated_with = "0.23.8"
app = marimo.App(width="medium")

@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    instructions = mo.md("""
# Caches

This notebook covers cache lookup, LRU eviction, recency updates, and capacity tradeoffs.

## Learning Goals
- Explain cache lookup, LRU eviction, recency updates, and capacity tradeoffs.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/12_caches/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-12_caches-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_lru_ops(capacity, ops):
        from collections import OrderedDict

        items = OrderedDict()
        steps = []
        for op, key, *rest in ops:
            if op == "put":
                value = rest[0]
                if key in items:
                    items.move_to_end(key)
                items[key] = value
                evicted = None
                if len(items) > capacity:
                    evicted = items.popitem(last=False)
                note = f"put({key!r}, {value}) -> MRU"
                if evicted:
                    note += f", evicted {evicted[0]!r}"
            else:
                if key not in items:
                    note = f"get({key!r}) -> miss (None)"
                else:
                    items.move_to_end(key)
                    note = f"get({key!r}) -> {items[key]}, moved to MRU"
            entries = [f"{k}={v}" for k, v in items.items()]
            steps.append({"entries": entries, "note": note})
        return steps

    capacity = 2
    sample_ops = [("put", "a", 1), ("put", "b", 2), ("get", "a"), ("put", "c", 3), ("get", "b")]
    steps = _trace_lru_ops(capacity, sample_ops)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_stack_or_queue

    current = steps[step_slider.value]
    mru_index = len(current["entries"]) - 1 if current["entries"] else None
    visualize_tab = mo.vstack([
        step_slider,
        render_stack_or_queue(current["entries"], highlight_index=mru_index, highlight_label="MRU"),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
