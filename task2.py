from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    key: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def insert(root: Optional[Node], key: int) -> Node:
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def find_min(root: Optional[Node]) -> int:
    """
    Знаходить найменше значення у двійковому дереві пошуку або AVL-дереві.
    У таких деревах мінімальний елемент завжди у крайньому лівому вузлі.
    """
    if root is None:
        raise ValueError("Дерево порожнє")

    current = root
    while current.left:
        current = current.left
    return current.key


if __name__ == "__main__":
    # Приклад використання
    values = [10, 5, 2, 7, 15, 12, 18, 17, 20]
    tree_root: Optional[Node] = None
    for val in values:
        tree_root = insert(tree_root, val)

    print("Найменше значення у дереві:", find_min(tree_root))
