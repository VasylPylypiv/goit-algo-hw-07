from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    key: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def insert(root: Optional[Node], key: int) -> Node:
    """Звичайна вставка у двійкове дерево пошуку без балансування."""
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def sum_values(root: Optional[Node]) -> int:
    """Рекурсивно рахує суму всіх ключів у дереві."""
    if root is None:
        return 0
    return root.key + sum_values(root.left) + sum_values(root.right)


if __name__ == "__main__":
    values = [10, 5, 2, 7, 15, 12, 18, 17, 20]
    tree_root: Optional[Node] = None
    for val in values:
        tree_root = insert(tree_root, val)

    print("Сума всіх значень у дереві:", sum_values(tree_root))
