# Recursion and Invariants

## Learning Goals
- Explain recursive decomposition, base cases, and loop invariants.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/03_recursion_and_invariants/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/03_recursion_and_invariants/tests`.
6. Run `uv run pytest modules/03_recursion_and_invariants/tests` to verify the reference solution.

## Background

## What Problem Does This Solve?

Some problems are naturally defined in terms of smaller versions of themselves: `n!` is `n` times `(n-1)!`, the sum of a list is its first element plus the sum of the rest, and "is this list sorted" can be checked one adjacent pair at a time. Recursion solves these by letting a function call itself on a smaller piece of the same problem, trusting that the smaller call will return the right answer -- you only have to prove the logic works for one step plus a base case, not the whole problem at once. The naive alternative is writing a bespoke iterative solution for each such problem from scratch; recursion gives a uniform template (base case + recursive case) that applies broadly, though not always most efficiently.

## Core Idea

Every recursive function here follows the same shape: a **base case** that can be answered directly without recursing, and a **recursive case** that reduces the problem and trusts the recursive call to solve it. `factorial` bottoms out at `n in (0, 1)`; `recursive_sum` bottoms out when `start >= len(values)`, meaning there's nothing left to add. The trustworthy part of recursion is really an inductive argument -- literally proof by induction, wearing code: the base case is the induction's anchor, and the recursive case is the inductive step ("if `factorial(n-1)` is correct, then `n * factorial(n-1)` is correct for `factorial(n)`"). A loop invariant is the same idea aimed at iteration: it's the inductive hypothesis you re-establish on every pass of the loop, so base case : recursive case :: invariant-before-loop : invariant-preserved-each-iteration. `is_sorted`, by contrast, is written iteratively -- it walks the list with a single loop checking `values[i-1] > values[i]` at each step, so despite living in this module, it never calls itself. Its **loop invariant** is worth stating precisely: after each iteration of the loop, every adjacent pair examined so far has been non-decreasing; if that invariant ever fails, the function returns `False` immediately rather than continuing to check.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `factorial` | O(n) | O(n) call stack -- Python has no tail-call optimization |
| `recursive_sum` | O(n) | O(n) call stack, one frame per element |
| `is_sorted` | O(n) | O(1) -- plain iterative loop, no recursion |

The O(n) space for `factorial` and `recursive_sum` is not optional overhead -- every recursive call keeps its own stack frame alive until it returns, and Python does not collapse or optimize away tail calls the way some functional languages do (Scheme's language standard *requires* tail-call elimination, so an idiomatic Scheme loop is literally a recursive call that reuses its own frame -- Python deliberately chose not to do this, partly to keep stack traces intact). That means `recursive_sum` on a list of a few thousand items can hit Python's default recursion limit (1000 frames) and raise `RecursionError` well before it hits any asymptotic wall, exactly the same practical caveat the graphs module flags for recursive `dfs` (see `16_graphs`).

## Where You'll See This in the Real World

Tree and graph traversal (see `06_binary_search_trees`, `16_graphs`) are naturally recursive because trees are themselves recursively defined -- a tree is a node plus two smaller trees. Parsers and compilers use recursive descent to handle nested grammar (an expression can contain a parenthesized expression, which can contain another expression). Divide-and-conquer sorts like merge sort (`17_sorting_algorithms`) are recursion applied to the "split, solve smaller pieces, combine" pattern. Loop invariants, the non-recursive half of this module, are the backbone of formally proving any loop-based algorithm correct -- including the shrinking-search-space invariant behind binary search (`02_binary_search`).

## Tradeoffs & Alternatives

Every recursive function can be rewritten iteratively with an explicit stack, trading Python's automatic call-stack bookkeeping for a manual one you control -- `depth_first_order` in `05_stacks_and_queues` is exactly that rewrite of recursive DFS, using an explicit `Stack` instead of the call stack, which avoids Python's recursion-depth ceiling entirely. Recursion tends to produce shorter, more directly-provable code when the problem is naturally self-similar (trees, nested structures), while iteration is usually the safer default in Python specifically because of the recursion limit and the per-frame memory cost that a tight iterative loop doesn't pay.

## A Bit of History

The mathematical theory underlying recursion -- recursive function theory -- was developed in the 1930s by logicians including Kurt Godel, Alonzo Church, and Stephen Kleene as part of formalizing what it means for a function to be "computable," well before electronic computers existed to run such functions. The formal tool for proving loops correct, the loop invariant, is most associated with Robert W. Floyd's 1967 paper "Assigning Meanings to Programs" and was extended into a full axiomatic system for reasoning about programs by C.A.R. Hoare in 1969 -- together their work is the foundation of what's now called Hoare logic, still the standard framework for formally verifying loop-based code.

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
