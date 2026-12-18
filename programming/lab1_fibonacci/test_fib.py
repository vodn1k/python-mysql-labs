"""Check Fibonacci filtering, generation and coroutine requests."""
import unittest
import gen_fib as fib


class FibonacciTests(unittest.TestCase):
    """Exercise public behavior, including protocol boundaries."""

    def test_filter_protocols(self):
        """Keep order and duplicates using either iteration protocol."""
        for cls in (fib.FibonacchiLst, fib.FibonacchiLstGetItem):
            with self.subTest(cls=cls.__name__):
                self.assertEqual(list(cls([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1])), [0, 1, 2, 3, 5, 8, 1])
                self.assertEqual(list(cls([])), [])
                self.assertEqual(list(cls([-8, -1, 4, 6])), [])
                self.assertEqual(list(cls([13, 1, 1, 0, 13])), [13, 1, 1, 0, 13])
                self.assertEqual(list(cls([True, 1.0, '1', None, 1])), [1])

    def test_iterator_exhaustion(self):
        """An exhausted iterator must remain exhausted."""
        it = fib.FibonacchiLst([4, 1])
        self.assertIs(iter(it), it)
        self.assertEqual(next(it), 1)
        for _ in range(2):
            with self.assertRaises(StopIteration):
                next(it)

    def test_getitem_boundary(self):
        """Sequence iteration stops on IndexError and supports repeat reads."""
        seq = fib.FibonacchiLstGetItem([4, 8, 1])
        self.assertEqual(seq[0], 8)
        self.assertEqual(list(seq), [8, 1])
        self.assertEqual(list(seq), [8, 1])
        with self.assertRaises(IndexError):
            _ = seq[2]

    def test_generation(self):
        """Both generation implementations produce exactly n values."""
        for cls in (fib.FibonacciIterator, fib.FibonacciGetItem):
            for n, expected in [(0, []), (1, [0]), (2, [0, 1]), (8, [0, 1, 1, 2, 3, 5, 8, 13])]:
                self.assertEqual(list(cls(n)), expected)

    def test_send_without_next(self):
        """Consecutive sends must process every supplied request."""
        gen = fib.my_genn()
        self.assertEqual(gen.send(3), [0, 1, 1])
        self.assertEqual(gen.send(5), [0, 1, 1, 2, 3])
        self.assertEqual(gen.send(8), [0, 1, 1, 2, 3, 5, 8, 13])
        self.assertEqual(gen.send(0), [])
        first = gen.send(2)
        first.append(99)
        self.assertEqual(gen.send(2), [0, 1])
        gen.close()

    def test_invalid_counts(self):
        """Reject negative and noninteger counts explicitly."""
        for value, error in [(-1, ValueError), (True, TypeError), (2.5, TypeError), ('3', TypeError), (None, TypeError)]:
            for cls in (fib.FibonacciIterator, fib.FibonacciGetItem):
                with self.assertRaises(error):
                    cls(value)
            gen = fib.my_genn()
            with self.assertRaises(error):
                gen.send(value)
            gen.close()

    def test_large_membership(self):
        """Membership uses exact integers beyond floating point precision."""
        values = list(fib.FibonacciIterator(200))
        self.assertTrue(fib.is_fibonacci(values[-1]))
        self.assertFalse(fib.is_fibonacci(values[-1] + 1))


if __name__ == '__main__':
    unittest.main()
