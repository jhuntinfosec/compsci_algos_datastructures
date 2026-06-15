# Computer Science Algorithms and Data Structures in Python

This project is a marimo-based learning guide for Python-ready beginners who want to learn core computer science and data structure concepts through executable notebooks.

The curriculum follows the concept sequence of `sources/datastructuresthefunway.pdf` and adds a few prerequisite and capstone modules for Big O, recursion, invariants, testing, and tradeoff analysis. The writing and exercises in this repository are original.

## Setup

```bash
uv sync
```

## Work Through a Module

The repository has a series of modules (e.g., `01_big_o`, `02_binary_search`, etc.) located in the `modules/` directory.

To work through a specific module (for example, `02_binary_search`), follow this workflow:

1. **Read the Guide:** Open the marimo notebook for the lesson, which explains and visualizes the concepts.
   ```bash
   uv run marimo edit modules/02_binary_search/guide.py
   ```
2. **Write Code:** Open the exercise implementation file in your IDE and fill out the `TODO`s.
   ```text
   modules/02_binary_search/exercise_impl.py
   ```
3. **Test Your Work:** Run the test suite targeting your student implementation file to see if your code is correct.
   ```bash
   MODULE_UNDER_TEST=exercise_impl uv run pytest modules/02_binary_search/tests
   ```

### Check the Solution (Optional)

If you get stuck or want to compare your work to the reference implementation, you can run the solution guide and its tests:

```bash
uv run marimo run modules/02_binary_search/solution.py
uv run pytest modules/02_binary_search/tests
```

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
