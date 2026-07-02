# Tries

## Learning Goals
- Explain character-by-character lookup, prefix search, insertion, and autocomplete.
- Implement the core operations in Python without relying on Python's built-in high-level equivalent.
- Describe the runtime and memory tradeoffs of the implementation.
- Use the tests as a correctness contract before checking the full solution.

## How to Use This Module
1. Open `guide.py` with `uv run marimo edit modules/07_tries/guide.py`.
2. Open `exercise_impl.py` in your IDE or text editor.
3. Use the marimo guide for context while you fill in each TODO in `exercise_impl.py`.
4. Compare with `solution.py` only after you have a working attempt.
5. Run `MODULE_UNDER_TEST=exercise_impl uv run pytest modules/07_tries/tests`.
6. Run `uv run pytest modules/07_tries/tests` to verify the reference solution.

## Background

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

## Key Concepts
This module is part of a Python-ready beginner path through data structures and computer science. Keep notes on:
- The shape of the data in memory.
- The invariant that must stay true after every operation.
- Best, average, and worst-case behavior when those differ.
- What workload would make this structure the right or wrong choice.
