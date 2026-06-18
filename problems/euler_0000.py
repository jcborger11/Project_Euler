"""Problem Zero — Sum of odd squares

A number is a perfect square if it is the square of a positive integer.
For example, 25 is a square number because 5² = 25; it is also an odd square.

The first 5 square numbers are 1, 4, 9, 16, 25. The sum of the odd squares
among them is 1 + 9 + 25 = 35.

Among the first 143,000 square numbers, what is the sum of all the odd squares?
"""


def sum_odd_squares_among_first_n(n: int) -> int:
    """Sum odd squares among the first n positive square numbers (1² … n²)."""
    tally = 0
    for odd in range(1, n + 1, 2):
        tally += odd ** 2
    return tally


def verify_examples() -> None:
    assert sum_odd_squares_among_first_n(5) == 35


def solve() -> int:
    return sum_odd_squares_among_first_n(143_000)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
