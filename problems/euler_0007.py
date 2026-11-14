"""Project Euler Problem 7 — 10001st Prime

https://projecteuler.net/problem=7

By listing the first six prime numbers: 2, 3, 5, 7, 11, and 13, we can see that
the 6th prime is 13.

What is the 10 001st prime number?
"""


def nth_prime(n: int) -> int:
    """Return the nth prime number (1-indexed). John implements the approach."""
    raise NotImplementedError


def verify_examples() -> None:
    assert nth_prime(6) == 13


def solve() -> int:
    return nth_prime(10_001)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
