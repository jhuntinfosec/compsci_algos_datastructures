"""Shared step-visualization renderers for marimo guide notebooks."""

import marimo as mo

_BG = "#0f1117"
_BORDER = "#2a2e3a"
_TEXT = "#d8dae0"
_MUTED = "#6b7280"
_HIGHLIGHT_COLORS = {
    "primary": "#f5e663",
    "secondary": "#8be9fd",
    "tertiary": "#bd93f9",
}
_FONT = "font-family: 'JetBrains Mono', monospace; font-size: 0.92rem;"


def _wrap(inner: str) -> "mo.Html":
    return mo.Html(
        f'<div style="background:{_BG};border:1px solid {_BORDER};border-radius:6px;'
        f'padding:1rem 1.25rem;color:{_TEXT};{_FONT}">{inner}</div>'
    )


def _label_color(label: str, palette_index: int) -> str:
    colors = list(_HIGHLIGHT_COLORS.values())
    return colors[palette_index % len(colors)]


def _cell(text: str, *, border_color: str, label: str | None = None) -> str:
    label_html = (
        f'<div style="font-size:0.7rem;color:{border_color};margin-bottom:2px;'
        f'text-transform:uppercase;letter-spacing:0.05em;">{label}</div>'
        if label
        else '<div style="height:14px;"></div>'
    )
    return (
        '<div style="display:inline-flex;flex-direction:column;align-items:center;margin:0 4px;">'
        f"{label_html}"
        f'<div style="border:2px solid {border_color};border-radius:4px;padding:0.4rem 0.7rem;'
        f'min-width:1.5rem;text-align:center;">{text}</div>'
        "</div>"
    )


def render_sequence(values: list, highlights: list[tuple[int, str]] | None = None) -> "mo.Html":
    """Render a sequence as boxed cells, with labeled highlights on specific indices.

    highlights is a list of (index, label) pairs so more than one label (e.g. low and mid
    landing on the same index) can be attached to the same cell.
    """
    highlights = highlights or []
    labels_by_index: dict[int, list[str]] = {}
    for index, label in highlights:
        if index is not None:
            labels_by_index.setdefault(index, []).append(label)

    palette = {label: i for i, label in enumerate(dict.fromkeys(label for _, label in highlights))}
    cells = []
    for index, value in enumerate(values):
        if index in labels_by_index:
            label = " / ".join(labels_by_index[index])
            color = _label_color(labels_by_index[index][0], palette[labels_by_index[index][0]])
        else:
            label, color = None, _BORDER
        cells.append(_cell(str(value), border_color=color, label=label))

    index_row = "".join(
        f'<div style="display:inline-block;width:calc(100%/{len(values)} - 8px);'
        f'margin:0 4px;text-align:center;color:{_MUTED};font-size:0.75rem;">{i}</div>'
        for i in range(len(values))
    )
    return _wrap(f'<div>{"".join(cells)}</div><div style="margin-top:6px;">{index_row}</div>')


def render_linked_chain(values: list, pointers: list[tuple[int, str]] | None = None) -> "mo.Html":
    """Render a linked list as boxes joined by arrows, with labeled pointers on specific nodes.

    pointers is a list of (index, label) pairs so more than one pointer can land on the same node.
    """
    pointers = pointers or []
    labels_by_index: dict[int, list[str]] = {}
    for index, label in pointers:
        if index is not None:
            labels_by_index.setdefault(index, []).append(label)
    palette = {label: i for i, label in enumerate(dict.fromkeys(label for _, label in pointers))}
    parts = []
    for index, value in enumerate(values):
        if index in labels_by_index:
            label = " / ".join(labels_by_index[index])
            color = _label_color(labels_by_index[index][0], palette[labels_by_index[index][0]])
        else:
            label, color = None, _BORDER
        parts.append(_cell(str(value), border_color=color, label=label))
        if index < len(values) - 1:
            parts.append(f'<span style="color:{_MUTED};margin:0 2px;">&rarr;</span>')
    parts.append(f'<span style="color:{_MUTED};margin-left:4px;">&rarr; None</span>')
    return _wrap("".join(parts))


def render_stack_or_queue(items: list, highlight_index: int | None = None, highlight_label: str = "top") -> "mo.Html":
    """Render a stack or queue as a single lane of boxes, with one end labeled."""
    cells = [
        _cell(str(value), border_color=_HIGHLIGHT_COLORS["primary"], label=highlight_label)
        if index == highlight_index
        else _cell(str(value), border_color=_BORDER)
        for index, value in enumerate(items)
    ]
    if not cells:
        return _wrap(f'<span style="color:{_MUTED};">(empty)</span>')
    return _wrap("".join(cells))


def render_tree(node: dict | None, highlight_values: set | None = None, depth: int = 0) -> "mo.Html":
    """Render a tree from {"value": ..., "children": [node, ...]} dicts, indented by depth."""
    highlight_values = highlight_values or set()
    return _wrap(_render_tree_inner(node, highlight_values, depth))


def _render_tree_inner(node: dict | None, highlight_values: set, depth: int) -> str:
    if node is None:
        return ""
    color = _HIGHLIGHT_COLORS["primary"] if node["value"] in highlight_values else _BORDER
    indent = depth * 28
    html = (
        f'<div style="margin-left:{indent}px;padding:2px 0;">'
        f'<span style="border:2px solid {color};border-radius:4px;padding:0.2rem 0.6rem;">'
        f'{node["value"]}</span></div>'
    )
    for child in node.get("children", []):
        html += _render_tree_inner(child, highlight_values, depth + 1)
    return html


def render_buckets(buckets: list[list[tuple]], highlight_index: int | None = None) -> "mo.Html":
    """Render hash-table buckets as rows of key/value chips, with one bucket highlighted."""
    rows = []
    for index, bucket in enumerate(buckets):
        color = _HIGHLIGHT_COLORS["primary"] if index == highlight_index else _BORDER
        chips = "".join(
            f'<span style="border:1px solid {_MUTED};border-radius:3px;padding:0.15rem 0.5rem;'
            f'margin-right:4px;">{key}: {value}</span>'
            for key, value in bucket
        ) or f'<span style="color:{_MUTED};">(empty)</span>'
        rows.append(
            f'<div style="display:flex;align-items:center;border-left:3px solid {color};'
            f'padding:4px 0 4px 8px;margin-bottom:2px;">'
            f'<span style="color:{_MUTED};width:2rem;">[{index}]</span>{chips}</div>'
        )
    return _wrap("".join(rows))
