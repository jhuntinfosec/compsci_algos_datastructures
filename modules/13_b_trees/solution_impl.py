"""Reference implementation for B-Trees."""

from dataclasses import dataclass, field


@dataclass
class BTreeNode:
    leaf: bool = True
    keys: list = field(default_factory=list)
    children: list = field(default_factory=list)


def split_full_node(keys):
    if len(keys) % 2 == 0:
        raise ValueError("use an odd number of keys so one median is promoted")
    ordered = sorted(keys)
    middle = len(ordered) // 2
    return ordered[middle], ordered[:middle], ordered[middle + 1 :]


def search_node(keys, target):
    for index, key in enumerate(keys):
        if target == key:
            return index
        if target < key:
            return index
    return len(keys)


def btree_contains(root, target):
    node = root
    while node is not None:
        keys = node.get("keys", []) if isinstance(node, dict) else node.keys
        index = search_node(keys, target)
        if index < len(keys) and keys[index] == target:
            return True
        children = node.get("children", []) if isinstance(node, dict) else node.children
        node = children[index] if children else None
    return False


class BTree:
    def __init__(self, minimum_degree=2):
        if minimum_degree < 2:
            raise ValueError("minimum_degree must be at least 2")
        self.minimum_degree = minimum_degree
        self.root = BTreeNode()

    def contains(self, key):
        return self._contains(self.root, key)

    def _contains(self, node, key):
        index = search_node(node.keys, key)
        if index < len(node.keys) and node.keys[index] == key:
            return True
        if node.leaf:
            return False
        return self._contains(node.children[index], key)

    def insert(self, key):
        root = self.root
        max_keys = 2 * self.minimum_degree - 1
        if len(root.keys) == max_keys:
            new_root = BTreeNode(leaf=False, children=[root])
            self.root = new_root
            self._split_child(new_root, 0)
        self._insert_non_full(self.root, key)

    def _split_child(self, parent, child_index):
        degree = self.minimum_degree
        child = parent.children[child_index]
        sibling = BTreeNode(leaf=child.leaf)
        median = child.keys[degree - 1]
        sibling.keys = child.keys[degree:]
        child.keys = child.keys[: degree - 1]
        if not child.leaf:
            sibling.children = child.children[degree:]
            child.children = child.children[:degree]
        parent.keys.insert(child_index, median)
        parent.children.insert(child_index + 1, sibling)

    def _insert_non_full(self, node, key):
        index = len(node.keys) - 1
        if node.leaf:
            node.keys.append(None)
            while index >= 0 and key < node.keys[index]:
                node.keys[index + 1] = node.keys[index]
                index -= 1
            if index >= 0 and node.keys[index] == key:
                node.keys.pop()
                return
            node.keys[index + 1] = key
            return

        while index >= 0 and key < node.keys[index]:
            index -= 1
        if index >= 0 and node.keys[index] == key:
            return
        index += 1
        if len(node.children[index].keys) == 2 * self.minimum_degree - 1:
            self._split_child(node, index)
            if key > node.keys[index]:
                index += 1
            elif key == node.keys[index]:
                return
        self._insert_non_full(node.children[index], key)

    def traverse(self):
        return self._traverse(self.root)

    def _traverse(self, node):
        values = []
        for index, key in enumerate(node.keys):
            if not node.leaf:
                values.extend(self._traverse(node.children[index]))
            values.append(key)
        if not node.leaf:
            values.extend(self._traverse(node.children[-1]))
        return values
