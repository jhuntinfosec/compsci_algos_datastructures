"""marimo notebook for Hash Tables."""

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
# Hash Tables

This notebook covers hashing, collisions, chaining, probing, load factor, and resizing.

## Learning Goals
- Explain hashing, collisions, chaining, probing, load factor, and resizing.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/11_hash_tables/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-11_hash_tables-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_hash_inserts(items, capacity):
        buckets = [[] for _ in range(capacity)]
        steps = []
        for key, value in items:
            index = hash(key) % capacity
            bucket = buckets[index]
            for i, (existing_key, _existing_value) in enumerate(bucket):
                if existing_key == key:
                    bucket[i] = (key, value)
                    break
            else:
                bucket.append((key, value))
            steps.append({
                "buckets": [list(b) for b in buckets],
                "index": index,
                "note": f"set({key!r}, {value}) -> bucket[{index}]",
            })
        return steps

    sample_items = [("a", 1), ("b", 2), ("c", 3), ("d", 4), ("e", 5)]
    capacity = 5
    steps = _trace_hash_inserts(sample_items, capacity)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_buckets

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_buckets(current["buckets"], highlight_index=current["index"]),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
