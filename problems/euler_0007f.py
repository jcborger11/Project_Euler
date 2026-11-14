"""Project Euler Problem 7 — 10001st Prime (sieve-to-bound alternate)

https://projecteuler.net/problem=7

By listing the first six prime numbers: 2, 3, 5, 7, 11, and 13, we can see that
the 6th prime is 13.

What is the 10 001st prime number?

Sieve of Eratosthenes over 2..LIMIT: mark multiples only for primes at most
sqrt(LIMIT); afterward count unmarked values until the nth prime.
"""

from math import isqrt

LIMIT = 114_319
TARGET = 10_001


def nth_prime(n: int, limit: int = LIMIT) -> int:
    """Return the nth prime (2 is the 1st), sieving composites up to `limit`."""
    if n < 1:
        raise ValueError(f"n must be at least 1, got {n}")

    is_composite = [False] * (limit + 1)
    sieve_cutoff = isqrt(limit)
    count = 0

    for candidate in range(2, limit + 1):
        if is_composite[candidate]:
            continue

        count += 1
        if count == n:
            return candidate

        if candidate <= sieve_cutoff:
            for multiple in range(candidate * candidate, limit + 1, candidate):
                is_composite[multiple] = True

    raise RuntimeError(
        f"Did not find the {n}th prime within limit {limit} "
        f"(found {count} primes)"
    )


def verify_examples() -> None:
    assert nth_prime(6) == 13


def solve() -> int:
    return nth_prime(TARGET)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
