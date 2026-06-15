"""Reference implementation for Binary Search Trees."""

from dataclasses import dataclass


@dataclass
class BSTNode:
    key: int
    left: "BSTNode | None" = None
    right: "BSTNode | None" = None


def insert(root, key):
    if root is None:
        return BSTNode(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def contains(root, key):
    current = root
    while current is not None:
        if key == current.key:
            return True
        current = current.left if key < current.key else current.right
    return False


def inorder(root, acc=None):
    if acc is None:
        acc = []
    if root is not None:
        inorder(root.left, acc)
        acc.append(root.key)
        inorder(root.right, acc)
    return acc
