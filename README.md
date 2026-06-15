# Computer Science Algorithms and Data Structures in Python

This project is a marimo-based learning guide for Python-ready beginners who want to learn core computer science and data structure concepts through executable notebooks.

The curriculum follows the concept sequence of `sources/datastructuresthefunway.pdf` and adds a few prerequisite and capstone modules for Big O, recursion, invariants, testing, and tradeoff analysis. The writing and exercises in this repository are original.

## Setup

```bash
uv sync
```

## Work Through a Module

Use marimo for the lesson and your IDE or text editor for the student implementation file.

```bash
uv run marimo edit modules/02_binary_search/guide.py
# In your editor, implement TODOs in:
# modules/02_binary_search/exercise_impl.py
MODULE_UNDER_TEST=exercise_impl uv run pytest modules/02_binary_search/tests
uv run marimo run modules/02_binary_search/solution.py
uv run pytest modules/02_binary_search/tests
```

The marimo guide explains and visualizes the concept. The `exercise_impl.py` file is where students write code. The tests can target the student file or the reference solution.

## Curriculum

1. Big O and Measurement
2. Memory, Arrays, and Strings
3. Binary Search
4. Recursion and Invariants
5. Linked Lists
6. Stacks and Queues
7. Binary Search Trees
8. Tries
9. Heaps and Priority Queues
10. Grids and Spatial Search
11. Spatial Trees
12. Hash Tables
13. Caches
14. B-Trees
15. Bloom Filters
16. Skip Lists
17. Graphs
18. Capstone: Data Structure Tradeoffs
