"""marimo notebook for Bloom Filters."""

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
# Bloom Filters

This notebook covers compact membership tests, false positives, and tuning.

## Learning Goals
- Explain compact membership tests, false positives, and tuning.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/14_bloom_filters/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-14_bloom_filters-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_bloom_add(size, hash_count, items):
        bits = [False] * size
        steps = []

        def indexes(item):
            text = str(item)
            for seed in range(hash_count):
                yield hash((seed, text)) % size

        for item in items:
            idxs = list(indexes(item))
            for idx in idxs:
                bits[idx] = True
            steps.append({
                "bits": [int(b) for b in bits],
                "set_indexes": idxs,
                "note": f"add({item!r}) sets bits {idxs}",
            })
        return steps

    size = 16
    hash_count = 3
    sample_items = ["cat", "dog", "fish"]
    steps = _trace_bloom_add(size, hash_count, sample_items)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(idx, "set") for idx in current["set_indexes"]]
    visualize_tab = mo.vstack([step_slider, render_sequence(current["bits"], highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
