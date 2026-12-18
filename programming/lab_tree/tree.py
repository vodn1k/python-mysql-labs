"""Бинарное дерево варианта 1: левый потомок x * 2, правый x + 3."""

from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass
from typing import TypeAlias, TypedDict


class TreeDict(TypedDict):
    """Узел словаря с двумя позициями для потомков."""

    value: int
    left: TreeDict | None
    right: TreeDict | None


ListTree: TypeAlias = list["int | ListTree | None"]


@dataclass
class Node:
    """Альтернативное хранение узла в объекте dataclass."""

    value: int
    left: Node | None = None
    right: Node | None = None


def _validate(height: int, root: int) -> None:
    """Отклонить нецелые аргументы и отрицательную высоту."""
    if type(height) is not int or type(root) is not int:
        raise TypeError("height и root должны быть целыми числами")
    if height < 0:
        raise ValueError("height не может быть отрицательной")


def gen_bin_tree(height: int = 5, root: int = 1) -> TreeDict | None:
    """Построить дерево рекурсивно; height есть число уровней.

    Высота 0 возвращает None. Высота 1 возвращает только корень.
    Формулы применяются к значению текущего родителя.
    """
    _validate(height, root)
    if height == 0:
        return None
    return {
        "value": root,
        "left": gen_bin_tree(height - 1, root * 2),
        "right": gen_bin_tree(height - 1, root + 3),
    }


def gen_bin_tree_iterative(
    height: int = 5, root: int = 1
) -> TreeDict | None:
    """Построить то же дерево без рекурсии, используя стек."""
    _validate(height, root)
    if height == 0:
        return None
    result: TreeDict = {"value": root, "left": None, "right": None}
    stack: list[tuple[TreeDict, int]] = [(result, height)]
    while stack:
        node, remaining = stack.pop()
        if remaining == 1:
            continue
        left: TreeDict = {
            "value": node["value"] * 2, "left": None, "right": None
        }
        right: TreeDict = {
            "value": node["value"] + 3, "left": None, "right": None
        }
        node["left"], node["right"] = left, right
        stack.append((right, remaining - 1))
        stack.append((left, remaining - 1))
    return result


def level_order(tree: TreeDict | None) -> list[list[int]]:
    """Обойти дерево по уровням с очередью collections.deque."""
    if tree is None:
        return []
    queue = deque([tree])
    levels: list[list[int]] = []
    while queue:
        level: list[int] = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node["value"])
            for child in (node["left"], node["right"]):
                if child is not None:
                    queue.append(child)
        levels.append(level)
    return levels


def to_list(tree: TreeDict | None) -> ListTree | None:
    """Преобразовать дерево в списки [значение, слева, справа]."""
    if tree is None:
        return None
    return [tree["value"], to_list(tree["left"]), to_list(tree["right"])]


def to_node(tree: TreeDict | None) -> Node | None:
    """Преобразовать словарь в связанное дерево объектов Node."""
    if tree is None:
        return None
    return Node(tree["value"], to_node(tree["left"]), to_node(tree["right"]))


def main() -> None:
    """Вывести выбранное дерево и статистику в JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--height", type=int, default=5)
    parser.add_argument("--root", type=int, default=1)
    parser.add_argument(
        "--method", choices=("recursive", "iterative"), default="recursive"
    )
    args = parser.parse_args()
    build = (
        gen_bin_tree if args.method == "recursive"
        else gen_bin_tree_iterative
    )
    try:
        tree = build(args.height, args.root)
    except (TypeError, ValueError) as error:
        parser.error(str(error))
    levels = level_order(tree)
    print(json.dumps({
        "variant": 1,
        "method": args.method,
        "root": args.root,
        "height_levels": len(levels),
        "node_count": sum(map(len, levels)),
        "levels": levels,
        "tree": tree,
        "list_representation": to_list(tree),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
