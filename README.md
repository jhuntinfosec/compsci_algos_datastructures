# Computer Science Algorithms and Data Structures in Python

This project is a marimo-based learning guide for Python-ready beginners who want to learn core computer science and data structure concepts through executable notebooks.

The curriculum follows the concept sequence of `sources/datastructuresthefunway.pdf` and adds a few prerequisite and capstone modules for Big O, recursion, invariants, testing, and tradeoff analysis. The writing and exercises in this repository are original.

## Setup

```bash
uv sync
```

## Browser Hub

One command opens every lesson in the browser: a landing page linking to all 21
modules, each with Instructions / Visualize / Code tabs.

```bash
uv run python serve.py
# open http://localhost:8000
```

Use your IDE or text editor for the student implementation file alongside the browser:

```bash
# In your editor, implement TODOs in:
# modules/02_binary_search/exercise_impl.py
MODULE_UNDER_TEST=exercise_impl uv run pytest modules/02_binary_search/tests
uv run pytest modules/02_binary_search/tests
```

The Instructions tab explains the concept, the Visualize tab steps through the
algorithm on sample data, and the Code tab shows your current `exercise_impl.py`
with a link to the reference solution. The `exercise_impl.py` file is where students
write code. The tests can target the student file or the reference solution.

Prefer editing notebooks directly instead of the browser hub? Each module's
`guide.py` and `solution.py` also run standalone: `uv run marimo edit
modules/02_binary_search/guide.py`.

## Curriculum

1. Big O and Measurement (`modules/00_big_o_and_measurement`)
2. Memory, Arrays, and Strings (`modules/01_memory_arrays_strings`)
3. Binary Search (`modules/02_binary_search`)
4. Recursion and Invariants (`modules/03_recursion_and_invariants`)
5. Linked Lists (`modules/04_linked_lists`)
6. Stacks and Queues (`modules/05_stacks_and_queues`)
7. Binary Search Trees (`modules/06_binary_search_trees`)
8. Tries (`modules/07_tries`)
9. Heaps and Priority Queues (`modules/08_heaps_priority_queues`)
10. Grids and Spatial Search (`modules/09_grids_spatial_search`)
11. Spatial Trees (`modules/10_spatial_trees`)
12. Hash Tables (`modules/11_hash_tables`)
13. Caches (`modules/12_caches`)
14. B-Trees (`modules/13_b_trees`)
15. Bloom Filters (`modules/14_bloom_filters`)
16. Skip Lists (`modules/15_skip_lists`)
17. Graphs (`modules/16_graphs`)
18. Sorting Algorithms (`modules/17_sorting_algorithms`)
19. Greedy and Dynamic Programming (`modules/18_greedy_dynamic_programming`)
20. Disjoint Set Union (DSU) (`modules/19_disjoint_set_union`)
21. Capstone: Data Structure Tradeoffs (`modules/20_capstone_tradeoffs`)
