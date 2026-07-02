"""marimo notebook for Greedy and Dynamic Programming."""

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
# Greedy and Dynamic Programming

This notebook covers greedy choices, knapsack, coin change, tabulation, and memoization.

## Learning Goals
- Explain greedy choices, knapsack, coin change, tabulation, and memoization.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/18_greedy_dynamic_programming/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

Many optimization problems -- maximize value, minimize cost, minimize count -- are too large to brute-force by trying every combination. This module covers two different strategies for taming that search space. Greedy algorithms make the locally best choice at each step and never look back, hoping (and, for the right problems, provably guaranteeing) that a sequence of locally optimal choices adds up to a globally optimal answer. Dynamic programming instead breaks a problem into overlapping subproblems, solves each subproblem exactly once, and reuses those answers -- avoiding the exponential blowup of recomputing the same subproblem repeatedly, which is what a naive recursive brute force would do.

## Core Idea

`fractional_knapsack` is greedy: it ranks every item by value-per-weight (`value / weight`) and takes as much as possible of the best-ratio item first, then the next-best, and so on, taking a *fraction* of the last item that doesn't fully fit (`value * (remaining / weight)`) to exactly fill the remaining capacity. This greedy strategy is provably optimal specifically because items are divisible -- always taking the highest-density item first can never be beaten by any other order when partial items are allowed. `coin_change` is dynamic programming, and it solves a problem where greedy would not be safe (greedily grabbing the largest coin first can strand you with an impossible remainder for arbitrary coin systems). It builds a `dp` array where `dp[i]` holds the minimum number of coins needed to make amount `i`, seeded with `dp[0] = 0` and everything else at infinity. For each coin, it updates every reachable amount `i` from `coin` up to the target: `dp[i] = min(dp[i], dp[i - coin] + 1)`. By the time all coins have been considered for all amounts, `dp[amount]` holds the true minimum -- this is **tabulation** (building the table bottom-up, smallest amounts first), and it works because the best way to make amount `i` only depends on already-solved smaller amounts. The same algorithm has a top-down twin, **memoization**: write the naive recursion (`best(i) = 1 + min(best(i - coin) for each coin)`), then cache each result the first time it's computed so repeated subproblems are answered from the cache -- in Python, often literally just `@functools.lru_cache` (see `12_caches`) on the recursive function. Both fill in the same set of subproblem answers; tabulation visits all of them in a fixed order with no recursion overhead, while memoization only visits subproblems the top-level question actually reaches, at the cost of recursion depth (`03_recursion_and_invariants`).

## Complexity

| Function | Time | Space |
|---|---|---|
| `fractional_knapsack` | O(n log n), dominated by sorting items by ratio | O(n) for the sorted copy |
| `coin_change` | O(coins x amount) | O(amount) for the `dp` array |

`coin_change`'s O(coins x amount) time bound is worth naming explicitly as **pseudo-polynomial**: it scales with the numeric *value* of `amount`, not with the size of its input representation (the number of bits needed to write `amount` down). An amount of one billion makes this loop run a billion times per coin, even though "one billion" is a tiny input to type -- this is why coin change and similar DP formulations can look fast in complexity notation but still be impractical for large numeric inputs, unlike genuinely polynomial algorithms such as merge sort (`17_sorting_algorithms`).

## Where You'll See This in the Real World

Greedy algorithms power Huffman coding (optimal prefix-free compression, building a tree by always merging the two lowest-frequency nodes) and job-scheduling heuristics; Dijkstra's and Prim's algorithms (`16_graphs`) are also greedy at their core, always expanding the cheapest known frontier option. Dynamic programming underlies `diff`/`git diff` and DNA sequence alignment (both solved via edit-distance DP), text justification in typesetting engines, and the actual 0/1 knapsack problem (the non-fractional version, unlike `fractional_knapsack` here) that shows up in resource-allocation and budgeting tools.

## Tradeoffs & Alternatives

Greedy algorithms are fast and simple but only correct for problems with the right mathematical structure (formally, exhibiting "optimal substructure" plus a "greedy-choice property") -- fractional knapsack has that structure, but the 0/1 knapsack variant (items can't be split) does not, and greedily taking the best ratio first can give a suboptimal or outright wrong answer there, which is exactly why 0/1 knapsack needs dynamic programming instead. Dynamic programming is more broadly applicable and always correct when subproblems overlap and the problem has optimal substructure, but it costs more time and space than greedy when greedy happens to be valid -- there's no reason to build a DP table for fractional knapsack when the greedy sort-and-take approach is both simpler and asymptotically cheaper. A practical test for whether DP applies at all: can you state the optimal answer for the full problem purely in terms of optimal answers to smaller instances of the *same* problem ("the fewest coins for amount `i` is one coin plus the fewest coins for some smaller amount")? If writing that sentence forces you to smuggle in extra information about *how* the smaller answers were reached, the substructure isn't there. DP tables also often shrink: when `dp[i]` only depends on the previous row of a 2-D table (as in classic 0/1 knapsack), keeping just that one row -- a "rolling array" -- cuts space from O(n x W) to O(W) without changing the time bound.

## A Bit of History

The term "dynamic programming" was coined by Richard Bellman in the 1950s while he worked at RAND Corporation; by his own later account, he chose the word "programming" partly to make the work sound impressive to a research-funding audience wary of anything labeled "mathematics." Greedy algorithms as a named strategy don't trace to one inventor or paper -- the idea of "make the locally best choice" is closer to a general algorithm-design pattern that different researchers formalized and applied to different problems (matroid theory later gave a rigorous account of exactly when greedy provably works), so it's fairer to describe greedy's history as gradual formalization rather than a single origin point.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-18_greedy_dynamic_programming-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _trace_coin_change(coins, amount):
        steps = []
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        def fmt(row):
            return ["-" if v == float("inf") else v for v in row]

        steps.append({"dp": fmt(dp), "i": None, "note": "init dp[0]=0, rest -"})
        for coin in coins:
            for i in range(coin, amount + 1):
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
                    steps.append({"dp": fmt(dp), "i": i, "note": f"coin={coin}: dp[{i}] = dp[{i - coin}]+1 = {dp[i]}"})
                else:
                    steps.append({"dp": fmt(dp), "i": i, "note": f"coin={coin}: dp[{i}] unchanged ({fmt(dp)[i]})"})
        return steps

    coins = [1, 2, 5]
    amount = 8
    steps = _trace_coin_change(coins, amount)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return steps, step_slider


@app.cell
def _(mo, steps, step_slider):
    from shared.viz import render_sequence

    current = steps[step_slider.value]
    highlights = [(current["i"], "checking")] if current["i"] is not None else []
    visualize_tab = mo.vstack([step_slider, render_sequence(current["dp"], highlights), mo.md(current["note"])])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
