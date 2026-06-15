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

Edit `exercise_impl.py`, run the tests against it, then compare against `solution.py`.

Suggested workflow:
1. Keep this marimo guide open for context and examples.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Fill in one TODO at a time, then run the local tests against your exercise file.
""")
    return


@app.cell
def _():
    import inspect
    import exercise_impl

    exercise_source = inspect.getsource(exercise_impl)
    return exercise_impl, exercise_source


@app.cell
def _(mo, exercise_source):
    mo.md("## Student Exercise File\n\n`exercise_impl.py` is shown below for reference. Edit that file in your IDE or text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n```python\n" + exercise_source + "\n```")
    return


if __name__ == "__main__":
    app.run()
