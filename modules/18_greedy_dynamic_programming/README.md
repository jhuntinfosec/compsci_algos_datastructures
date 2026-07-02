# Greedy and Dynamic Programming

## Learning Goals
- Explain greedy choices, knapsack, coin change, tabulation, and memoization.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/18_greedy_dynamic_programming/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/18_greedy_dynamic_programming/tests`.
6. Run `uv run pytest modules/18_greedy_dynamic_programming/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
