"""marimo notebook for Tries."""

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
# Tries

This notebook covers character-by-character lookup, prefix search, insertion, and autocomplete.

## Learning Goals
- Explain character-by-character lookup, prefix search, insertion, and autocomplete.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## Suggested Workflow
1. Read this tab, then check **Visualize** to see the mechanism in action on sample data.
2. Open `exercise_impl.py` in your IDE or text editor and fill in one TODO at a time.
3. Run the local tests against your file:
   `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/07_tries/tests`
4. Check **Code** below to see your file's current state without leaving the browser.
5. Only after a working attempt, open the reference solution linked from the Code tab.
""")
    return (instructions,)


@app.cell
def _(mo):
    background = mo.md("""

## What Problem Does This Solve?

Autocomplete needs to answer "which words start with `da`?" fast, over a dictionary that might hold hundreds of thousands of entries. Storing words in a hash table (`11_hash_tables`) gives you O(1) exact lookup, but hashing destroys any relationship between similar strings -- `"data"` and `"date"` hash to unrelated buckets, so "give me everything starting with this prefix" forces a full scan. A trie solves this by indexing strings character by character instead of hashing them whole: every prefix in the dataset becomes a shared path from the root, so words with a common prefix literally share the same nodes.

## Core Idea

Each `TrieNode` holds a `children` dict (mapping the next character to the next node) and an `is_word` flag marking "a complete word ends here, not just a prefix." `add` walks the word one character at a time, using `children.setdefault(char, TrieNode())` to reuse an existing branch or create a new one, then marks the final node's `is_word = True`. `contains` does the same walk but fails fast the moment a character isn't present, and requires `is_word` at the end -- this is what distinguishes it from `starts_with`, which walks the same path but doesn't care whether that final node terminates a real word. `autocomplete` combines both ideas: first it walks down to the node representing the prefix (returning `[]` immediately if the prefix isn't even present), then runs a DFS from that node, collecting every word beneath it, visiting children in sorted order so results come back alphabetically.

## Complexity

| Operation | Time | Space |
|---|---|---|
| `add` | O(k), k = length of the word | O(k) new nodes in the worst case (no shared prefix) |
| `contains` / `starts_with` | O(k) | O(1) extra |
| `autocomplete` | O(p + s log b + t) -- p = prefix length, s = nodes in the matching subtree, b = branching factor per node (from `sorted(children.items())`), t = total characters across all matched words (from `path + char` string building) | O(t) for the result list |

Unlike a hash table or BST, trie operations don't depend on how many *other* words are stored -- only on the length of the word or prefix you're asking about. That's the whole appeal for prefix queries. `autocomplete`'s cost is dominated by how many words actually match, not the size of the whole dictionary, but note this implementation rebuilds the growing string via `path + char` at every recursive call, which is O(k) per concatenation rather than O(1) -- fine for typical word lengths, but a real cost if this were applied to much longer strings.

## Where You'll See This in the Real World

Autocomplete and search-as-you-type in browsers, IDEs, and phone keyboards are the canonical trie use case. IP routing tables use a binary trie variant to find the longest matching prefix for a destination address (longest-prefix match). Spell-checkers use tries to enumerate "words within one edit of this prefix." Some compilers and interpreters use trie-like structures for tokenizing keyword sets efficiently.

## Tradeoffs & Alternatives

A hash table (`11_hash_tables`) beats a trie for pure exact-match membership -- O(1) average versus O(k) -- and uses less memory when words don't share prefixes, since a trie's per-character node overhead (a whole `TrieNode` with its own `children` dict per character) can exceed the string itself for sparse dictionaries. The standard fix for that memory cost is the **compressed trie** (radix tree, or Patricia trie): collapse every chain of single-child nodes into one edge labeled with the whole substring, so `"data"` alone costs one node instead of four, and nodes only appear where paths actually branch -- the structure production systems (IP routing tables, Linux's kernel radix trees) actually use. A trie wins decisively the moment you need prefix queries, which a hash table cannot answer without scanning every key. A binary search tree (`06_binary_search_trees`) of sorted words can also answer prefix queries (via range search), but each comparison there costs O(k) to compare two whole strings, and you pay O(log n) of those -- a trie does one character-comparison per level and only as many levels as the string is long, independent of how many other words exist.

## A Bit of History

The name "trie" comes from "re**trie**val," coined by Edward Fredkin in a 1960 paper describing the structure for information retrieval, though pronounced "try" by most practitioners to distinguish it from "tree" in speech. Similar prefix-tree structures were independently described by Rene de la Briandais around the same period. Beyond that, precise credit for "who first used a trie" is not as cleanly settled as, say, the B-tree's origin, so it's fairest to treat Fredkin's naming as the well-documented anchor point rather than a claim of sole invention.

""")
    return (background,)


@app.cell
def _(mo):
    exercise_source = (mo.notebook_dir() / "exercise_impl.py").read_text()
    code_tab = mo.md(
        "`exercise_impl.py` is shown below for reference. Edit that file in your IDE or "
        "text editor, then run the module tests with `MODULE_UNDER_TEST=exercise_impl`.\n\n"
        "```python\n" + exercise_source + "\n```\n\n"
        "[View the reference solution](/m-07_tries-solution)"
    )
    return (code_tab,)


@app.cell
def _(mo):
    def _build_trie(words):
        root = {"children": {}, "is_word": False}
        for word in words:
            node = root
            for char in word:
                node = node["children"].setdefault(char, {"children": {}, "is_word": False})
            node["is_word"] = True
        return root

    def _to_render_tree(node, label="root"):
        return {
            "value": label,
            "children": [_to_render_tree(child, char) for char, child in sorted(node["children"].items())],
        }

    def _trace_trie_search(words, target):
        root = _build_trie(words)
        steps = []
        node = root
        visited = ["root"]
        steps.append({"visited": list(visited), "note": f"start search for {target!r} at root"})
        for char in target:
            if char not in node["children"]:
                steps.append({"visited": list(visited), "note": f"{char!r} not found, search fails"})
                return root, steps
            node = node["children"][char]
            visited.append(char)
            steps.append({"visited": list(visited), "note": f"follow {char!r}"})
        steps.append({"visited": list(visited), "note": f"end of {target!r}: is_word={node['is_word']}"})
        return root, steps

    words = ["cat", "car", "dog"]
    target = "car"
    root, steps = _trace_trie_search(words, target)
    render_root = _to_render_tree(root)
    step_slider = mo.ui.slider(0, len(steps) - 1, value=0, label="Step")
    return render_root, steps, step_slider


@app.cell
def _(mo, render_root, steps, step_slider):
    from shared.viz import render_tree

    current = steps[step_slider.value]
    visualize_tab = mo.vstack([
        step_slider,
        render_tree(render_root, set(current["visited"])),
        mo.md(current["note"]),
    ])
    return (visualize_tab,)


@app.cell
def _(mo, instructions, background, visualize_tab, code_tab):
    mo.ui.tabs({"Instructions": instructions, "Background": background, "Visualize": visualize_tab, "Code": code_tab})
    return


@app.cell
def _(mo):
    mo.Html('<style>.module-nav-sidebar {position:fixed;top:60px;right:0;width:34px;max-height:calc(100vh - 60px);overflow:hidden;border-left:1px solid #e5e7eb;background:#fafafa;font-family:-apple-system,sans-serif;z-index:30;transition:width 0.15s ease;}.module-nav-sidebar:hover {width:220px;overflow-y:auto;}.module-nav-handle {writing-mode:vertical-rl;text-orientation:mixed;padding:0.75rem 0.5rem;font-weight:800;font-size:0.72rem;letter-spacing:0.05em;color:#374151;white-space:nowrap;}.module-nav-sidebar:hover .module-nav-handle { display: none; }.module-nav-links { display: none; padding: 0.75rem 0.6rem; }.module-nav-sidebar:hover .module-nav-links { display: block; }@media (max-width: 900px) { .module-nav-sidebar { display: none; } }</style><div class="module-nav-sidebar"><div class="module-nav-handle">&#9776; MODULES</div><div class="module-nav-links"><a href="/" style="display:block;margin-bottom:0.6rem;font-weight:800;font-size:0.85rem;text-decoration:none;color:#111827;">&larr; All modules</a><a href="/m-00_big_o_and_measurement" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">00. Big O and Measurement</a><a href="/m-01_memory_arrays_strings" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">01. Memory, Arrays, and Strings</a><a href="/m-02_binary_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">02. Binary Search</a><a href="/m-03_recursion_and_invariants" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">03. Recursion and Invariants</a><a href="/m-04_linked_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">04. Linked Lists</a><a href="/m-05_stacks_and_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">05. Stacks and Queues</a><a href="/m-06_binary_search_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">06. Binary Search Trees</a><a href="/m-07_tries" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;background:#dbeafe;color:#1e3a8a;font-weight:700;">07. Tries</a><a href="/m-08_heaps_priority_queues" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">08. Heaps and Priority Queues</a><a href="/m-09_grids_spatial_search" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">09. Grids and Spatial Search</a><a href="/m-10_spatial_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">10. Spatial Trees</a><a href="/m-11_hash_tables" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">11. Hash Tables</a><a href="/m-12_caches" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">12. Caches</a><a href="/m-13_b_trees" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">13. B-Trees</a><a href="/m-14_bloom_filters" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">14. Bloom Filters</a><a href="/m-15_skip_lists" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">15. Skip Lists</a><a href="/m-16_graphs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">16. Graphs</a><a href="/m-17_sorting_algorithms" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">17. Sorting Algorithms</a><a href="/m-18_greedy_dynamic_programming" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">18. Greedy and Dynamic Programming</a><a href="/m-19_disjoint_set_union" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">19. Disjoint Set Union (DSU)</a><a href="/m-20_capstone_tradeoffs" style="display:block;padding:0.35rem 0.6rem;margin:1px 0;border-radius:4px;text-decoration:none;font-size:0.8rem;line-height:1.3;color:#374151;">20. Capstone: Data Structure Tradeoffs</a></div></div>')
    return


if __name__ == "__main__":
    app.run()
