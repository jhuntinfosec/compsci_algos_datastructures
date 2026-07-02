# Big O and Measurement

## Learning Goals
- Explain runtime growth, memory tradeoffs, timing experiments, and asymptotic notation.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/00_big_o_and_measurement/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/00_big_o_and_measurement/tests`.
6. Run `uv run pytest modules/00_big_o_and_measurement/tests` to verify the reference solution.

## Background

## What Problem Does This Solve?

"Is this fast?" is a meaningless question without a second half: fast for what input size? A function that takes 3 milliseconds on 10 items and 3 seconds on 10,000 items is not simply "fast" or "slow" -- it has a *growth rate*, and that rate is what determines whether it survives contact with real-world data. Big O notation solves the problem of comparing algorithms independent of any particular machine, language, or input size, by describing how the *number of operations* scales as the input grows. This module also draws a line between counting operations on paper and actually timing code, because the two don't always agree in the ways beginners expect.

## Core Idea

`constant_lookup` does the same fixed amount of work no matter how large `values` is -- one bounds check, one index -- so it's O(1). `linear_contains` may have to inspect every element before concluding the target isn't there, so its cost grows directly with `len(values)`: O(n). `count_operations_for_nested_loop` is the more subtle case: the inner loop runs `i + 1` times for each `i` from `0` to `n - 1`, so the total number of `count += 1` calls is `1 + 2 + ... + n`, the classic triangular sum `n(n+1)/2`. The `n^2` term dominates as `n` grows, which is why this is O(n^2) even though no line of code literally says "square this." That's the core skill this module builds: counting how many times the innermost operation executes as a function of input size, then keeping only the dominant term.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `constant_lookup` | O(1) | O(1) |
| `linear_contains` | O(n) worst/average, O(1) best (target is first) | O(1) |
| `count_operations_for_nested_loop` | O(n^2) -- triangular sum n(n+1)/2 | O(1) |

Big O describes the worst case (or stated case) as input size grows without bound; it deliberately ignores constant factors and lower-order terms, which is why an O(n) algorithm with a huge constant can still be slower than an O(n^2) one on small, realistic inputs -- asymptotic notation is about *trend*, not a stopwatch reading. There's a second quiet assumption baked in: the **uniform cost model**, which treats every basic operation (one comparison, one memory access) as costing the same. Real hardware disagrees -- a read from CPU cache is roughly a hundred times faster than a read from main memory -- so an algorithm that scans memory sequentially can beat a "better" algorithm that jumps around, at sizes that matter. That gap between the paper model and the machine is exactly why this module pairs operation counting with actual measurement.

## Where You'll See This in the Real World

Every "will this scale?" conversation in software engineering is implicitly a Big O conversation: whether a database query degrades linearly or quadratically as row count grows, whether an API endpoint's response time is dominated by a nested loop over user records, whether a naive string-concatenation-in-a-loop turns an O(n) job into O(n^2). Interview-style algorithm questions exist largely because reasoning about growth rate is a proxy for whether someone can spot these problems before they hit production. Profilers and benchmarking tools (like Python's `timeit`) complement Big O by measuring wall-clock time on real hardware -- the two together answer "does this scale in theory?" and "is this actually fast enough here?"

## Tradeoffs & Alternatives

Counting operations on paper and timing code experimentally answer different questions and can disagree: a for-loop with a print statement inside might time slower than a vectorized equivalent doing the same O(n) work, because of interpreter overhead, cache locality, or I/O -- Big O says nothing about constant factors, and those constants are exactly what a stopwatch measures. Every other module in this curriculum leans on this vocabulary: binary search's O(log n) (see `02_binary_search`) is only a meaningful improvement over linear search's O(n) because you understand how those two curves diverge as n grows; a hash table's average O(1) lookup (see `11_hash_tables`) is worth learning to distrust in the worst case for exactly the reasons this module introduces.

## A Bit of History

The underlying notation was introduced by the German number theorist Paul Bachmann in 1894 to describe the growth of functions, and was popularized shortly after by Edmund Landau -- which is why Big O is sometimes called a "Landau symbol." It remained primarily a tool of pure mathematics for decades. Donald Knuth is widely credited with popularizing Big O notation specifically for algorithm analysis in computer science, notably through *The Art of Computer Programming* and a widely cited 1976 article standardizing its use, adapting a century-old mathematical tool into the standard vocabulary for describing algorithmic efficiency.

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
