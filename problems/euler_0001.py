"""Project Euler Problem 1 — Multiples of 3 or 5

https://projecteuler.net/problem=1

If we list all the natural numbers below 10 that are multiples of 3 or 5,
we get 3, 5, 6 and 9. The sum of these multiples is 23.

Find the sum of all the multiples of 3 or 5 below 1000.
"""


def sum_multiples_of_3_or_5_below(n: int) -> int:
    """Sum natural numbers below n that are multiples of 3 or 5."""
    tally = 0
    for number in range(1, n):
        if number % 3 == 0:
            tally += number
        elif number % 5 == 0:
            tally += number
    return tally


def verify_examples() -> None:
    assert sum_multiples_of_3_or_5_below(10) == 23


def solve() -> int:
    return sum_multiples_of_3_or_5_below(1000)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
