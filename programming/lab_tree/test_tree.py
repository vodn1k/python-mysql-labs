"""Проверки построения и представлений бинарного дерева."""

import unittest

import tree


class TreeTests(unittest.TestCase):
    """Проверить результаты на независимых ожидаемых примерах."""

    def test_small_tree(self) -> None:
        """Два уровня содержат корень и двух потомков."""
        expected = {
            "value": 1,
            "left": {"value": 2, "left": None, "right": None},
            "right": {"value": 4, "left": None, "right": None},
        }
        for build in (tree.gen_bin_tree, tree.gen_bin_tree_iterative):
            self.assertEqual(build(height=2), expected)

    def test_equivalence_and_size(self) -> None:
        """Обе реализации дают полное дерево заданной высоты."""
        for height in range(8):
            for root in (-3, 0, 1, 7):
                with self.subTest(height=height, root=root):
                    recursive = tree.gen_bin_tree(height, root)
                    self.assertEqual(
                        recursive, tree.gen_bin_tree_iterative(height, root)
                    )
                    levels = tree.level_order(recursive)
                    self.assertEqual(len(levels), height)
                    self.assertEqual(
                        sum(map(len, levels)), 2 ** height - 1
                    )
                    self.assertEqual(
                        [len(level) for level in levels],
                        [2 ** depth for depth in range(height)],
                    )

    def test_defaults(self) -> None:
        """Вариант 1 содержит пять уровней и 31 узел."""
        levels = tree.level_order(tree.gen_bin_tree())
        self.assertEqual(levels[:3], [[1], [2, 4], [4, 5, 8, 7]])
        self.assertEqual(len(levels), 5)
        self.assertEqual(sum(map(len, levels)), 31)

    def test_boundaries(self) -> None:
        """Нулевая высота означает пустое дерево, единица корень."""
        for build in (tree.gen_bin_tree, tree.gen_bin_tree_iterative):
            self.assertIsNone(build(0))
            self.assertEqual(
                build(1, -2), {"value": -2, "left": None, "right": None}
            )
            with self.assertRaises(ValueError):
                build(-1)
            for invalid in (True, 1.5, "2"):
                with self.assertRaises(TypeError):
                    build(invalid)
                with self.assertRaises(TypeError):
                    build(root=invalid)

    def test_alternative_containers(self) -> None:
        """Список и dataclass сохраняют значение и положение потомков."""
        original = tree.gen_bin_tree(2)
        self.assertEqual(
            tree.to_list(original),
            [1, [2, None, None], [4, None, None]],
        )
        node = tree.to_node(original)
        self.assertEqual(node.value, 1)
        self.assertEqual(node.left.value, 2)
        self.assertEqual(node.right.value, 4)
        self.assertIsNone(node.left.left)
        self.assertIsNone(tree.to_list(None))
        self.assertIsNone(tree.to_node(None))
        self.assertEqual(tree.level_order(None), [])

    def test_branches_are_independent(self) -> None:
        """Совпадение значений не должно объединять разные узлы."""
        original = tree.gen_bin_tree(4, 0)
        original["left"]["value"] = 999
        self.assertEqual(original["value"], 0)
        self.assertEqual(original["right"]["value"], 3)


if __name__ == "__main__":
    unittest.main()
