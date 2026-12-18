"""Generate Fibonacci numbers and filter a list with two iteration protocols."""
from collections.abc import Generator, Iterable, Iterator
from math import isqrt


def validate_count(n: int) -> None:
    """Require a nonnegative integer count, excluding bool."""
    if type(n) is not int:
        raise TypeError('Количество должно быть целым числом.')
    if n < 0:
        raise ValueError('Количество не может быть отрицательным.')


def is_fibonacci(value: object) -> bool:
    """Return whether value is a nonnegative integer Fibonacci number."""
    if type(value) is not int or value < 0:
        return False
    # For n >= 0, n is Fibonacci iff 5*n*n + 4 or 5*n*n - 4 is square.
    return any(x >= 0 and isqrt(x) ** 2 == x for x in (5 * value * value + 4, 5 * value * value - 4))


class FibonacchiLst(Iterator[int]):
    """Filter input values using __iter__ and __next__, retaining duplicates."""

    def __init__(self, values: Iterable[object]) -> None:
        """Save an iterator over the supplied values."""
        self._values = iter(values)

    def __iter__(self) -> 'FibonacchiLst':
        """Return this single-pass iterator."""
        return self

    def __next__(self) -> int:
        """Return the next Fibonacci member or propagate StopIteration."""
        for value in self._values:
            if is_fibonacci(value):
                return value
        raise StopIteration


class FibonacchiLstGetItem:
    """Filter input through the sequence protocol without __iter__."""

    def __init__(self, values: Iterable[object]) -> None:
        """Store matching values in input order for indexed access."""
        self._values = [value for value in values if is_fibonacci(value)]

    def __getitem__(self, index: int) -> int:
        """Return an indexed match; IndexError terminates sequence iteration."""
        return self._values[index]


class FibonacciIterator(Iterator[int]):
    """Generate the first n Fibonacci numbers with the iterator protocol."""

    def __init__(self, n: int) -> None:
        """Initialize a finite sequence starting with 0 and 1."""
        validate_count(n)
        self._remaining = n
        self._a, self._b = 0, 1

    def __iter__(self) -> 'FibonacciIterator':
        """Return this single-pass iterator."""
        return self

    def __next__(self) -> int:
        """Advance the recurrence once, stopping after n results."""
        if self._remaining == 0:
            raise StopIteration
        result = self._a
        self._a, self._b = self._b, self._a + self._b
        self._remaining -= 1
        return result


class FibonacciGetItem:
    """Generate Fibonacci numbers using only indexed sequence iteration."""

    def __init__(self, n: int) -> None:
        """Store the sequence length after checking it."""
        validate_count(n)
        self._n = n

    def __getitem__(self, index: int) -> int:
        """Calculate the requested term or raise IndexError at the boundary."""
        if not 0 <= index < self._n:
            raise IndexError(index)
        a, b = 0, 1
        for _ in range(index):
            a, b = b, a + b
        return a


def fib_elem_gen() -> Iterator[int]:
    """Yield the infinite Fibonacci sequence starting with 0, 1, 1."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def _requests() -> Generator[list[int] | None, int, None]:
    """Receive a count at each yield and yield its independent result list."""
    n = yield None
    while True:
        n = yield list(FibonacciIterator(n))


def my_genn() -> Generator[list[int] | None, int, None]:
    """Return a primed coroutine accepting consecutive send(n) requests.

    A request must be a nonnegative int. Invalid requests raise an exception
    and close the coroutine, following normal generator exception semantics.
    """
    coroutine = _requests()
    next(coroutine)
    return coroutine


def main() -> None:
    """Print the assignment examples and optionally generate n numbers."""
    import argparse
    parser = argparse.ArgumentParser(description='Ряд Фибоначчи и протоколы итерации')
    parser.add_argument('--n', type=int, default=8, help='число элементов ряда')
    args = parser.parse_args()
    if args.n < 0:
        parser.error('--n должен быть неотрицательным')
    values = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
    print('Фильтр __next__:', list(FibonacchiLst(values)))
    print('Фильтр __getitem__:', list(FibonacchiLstGetItem(values)))
    print('Ряд __next__:', list(FibonacciIterator(args.n)))
    print('Ряд __getitem__:', list(FibonacciGetItem(args.n)))
    coroutine = my_genn()
    for n in (3, 5, 8):
        print(f'send({n}):', coroutine.send(n))
    coroutine.close()


if __name__ == '__main__':
    main()
