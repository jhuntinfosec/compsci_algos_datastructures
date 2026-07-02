"""marimo notebook for Capstone: Data Structure Tradeoffs."""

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
# Capstone: Data Structure Tradeoffs

This notebook covers choosing structures by workload, amortized cost, tuning, and randomness.

## Learning Goals
- Explain choosing structures by workload, amortized cost, tuning, and randomness.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/20_capstone_tradeoffs/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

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

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-20_capstone_tradeoffs-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_recommend_structure(workload):
        checks = []
        steps = []

        needs_order = workload.get("ordered_iteration", False)
        checks.append(f"ordered_iteration={needs_order}")
        steps.append({"checks": list(checks), "note": f"read ordered_iteration={needs_order}"})

        many_prefix_queries = workload.get("prefix_queries", False)
        checks.append(f"prefix_queries={many_prefix_queries}")
        steps.append({"checks": list(checks), "note": f"read prefix_queries={many_prefix_queries}"})

        bounded_capacity = workload.get("bounded_capacity", False)
        checks.append(f"bounded_capacity={bounded_capacity}")
        steps.append({"checks": list(checks), "note": f"read bounded_capacity={bounded_capacity}"})

        approximate_membership = workload.get("approximate_membership", False)
        checks.append(f"approximate_membership={approximate_membership}")
        steps.append({"checks": list(checks), "note": f"read approximate_membership={approximate_membership}"})

        if approximate_membership:
            result = "bloom_filter"
        elif many_prefix_queries:
            result = "trie"
        elif bounded_capacity:
            result = "lru_cache"
        elif needs_order:
            result = "binary_search_tree"
        else:
            result = "hash_table"
        checks.append(f"result={result}")
        steps.append({"checks": list(checks), "note": f"recommend_structure(...) -> {result!r}"})
        return steps

    sample_workload = {"prefix_queries": True}
    steps = _trace_recommend_structure(sample_workload)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    last_index = len(current["checks"]) - 1
    visualize_tab = mo.vstack([
        step_slider,
        render_sequence(current["checks"], [(last_index, "latest")]),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
