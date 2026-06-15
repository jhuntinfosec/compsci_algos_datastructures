"""marimo notebook for Capstone: Data Structure Tradeoffs."""

import marimo

__generated_with = "0.20.0"
app = marimo.App(width="medium")

@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md("""
# Capstone: Data Structure Tradeoffs

This notebook covers choosing structures by workload, amortized cost, tuning, and randomness.

This solution notebook contains one complete reference implementation.

Suggested workflow:
1. Keep this marimo guide open for context and examples.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Fill in one TODO at a time, then run the local tests against your exercise file.
""")
    return


@app.cell
def _():
    import inspect
    import solution_impl

    solution_source = inspect.getsource(solution_impl)
    return solution_impl, solution_source


@app.cell
def _(mo, solution_source):
    mo.md("## Reference Implementation\n\n```python\n" + solution_source + "\n```")
    return


if __name__ == "__main__":
    app.run()
