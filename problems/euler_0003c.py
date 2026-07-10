"""Project Euler Problem 3 — Largest Prime Factor (Pollard rho)

https://projecteuler.net/problem=3

The prime factors of 13195 are 5, 7, 13 and 29.

What is the largest prime factor of the number 600851475143?

This solution uses Pollard's rho algorithm with Floyd's tortoise-and-hare cycle
detection.  Each pass finds one non-trivial factor of a composite number; we
repeat on the cofactor until every piece is prime.  A trial-division primality
check closes out small leftover cofactors once rho can no longer split them.

Interactive mode: prompt for n or use the PE3 default, then print full
factorization, largest prime factor, and per-pass rho step counts.
"""

from dataclasses import dataclass
from math import gcd, isqrt

# Pollard iteration: g(x) = x² + c (mod n).  c = 1 gives g(x) = x² + 1.
DEFAULT_START = 2
DEFAULT_C = 1
MAX_RHO_STEPS = 500_000
PROBLEM_N = 600851475143


class RhoRetry(RuntimeError):
    """gcd hit n — retry with a different c.  Carries steps consumed so far."""

    def __init__(self, steps: int) -> None:
        super().__init__(f"Pollard rho needs retry after {steps} steps")
        self.steps = steps


@dataclass(frozen=True)
class RhoPass:
    """One successful Pollard rho split of a composite."""

    composite: int
    factor: int
    cofactor: int
    steps: int


def pollard_step(x: int, n: int, c: int) -> int:
    """One Pollard rho iteration: g(x) = x² + c (mod n)."""
    return (x * x + c) % n


def pollard_rho(n: int, start: int = DEFAULT_START, c: int = DEFAULT_C) -> tuple[int, int]:
    """Return a non-trivial factor of composite n and the steps taken.

    The tortoise advances one step per iteration; the hare advances two.
    At each step we compute gcd(|tortoise − hare|, n).  A value greater than
    1 (but less than n) is a factor.  When gcd equals n the walk was unlucky —
    callers should retry with a different c.
    """
    tortoise = start
    hare = start

    for steps in range(1, MAX_RHO_STEPS + 1):
        tortoise = pollard_step(tortoise, n, c)
        hare = pollard_step(pollard_step(hare, n, c), n, c)

        factor = gcd(abs(tortoise - hare), n)
        if factor == n:
            raise RhoRetry(steps)
        if factor > 1:
            return factor, steps

    raise RuntimeError(f"Pollard rho exceeded {MAX_RHO_STEPS} steps for n={n}")


def pollard_rho_with_retry(n: int, start: int = DEFAULT_START) -> tuple[int, int]:
    """Find a factor, trying successive values of c when gcd hits n."""
    if n % 2 == 0:
        return 2, 0

    total_steps = 0
    for c in range(DEFAULT_C, DEFAULT_C + 20):
        try:
            factor, steps = pollard_rho(n, start=start, c=c)
            return factor, total_steps + steps
        except RhoRetry as exc:
            total_steps += exc.steps
            continue
    raise RuntimeError(f"Pollard rho could not factor {n} after trying multiple c values")


def is_prime(n: int) -> bool:
    """Trial division primality test.

    Once Pollard rho reduces cofactors to PE-scale size (√n is small), this
    exact check is fast and easy to follow — no need for rho on a prime.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = isqrt(n)
    for candidate in range(3, limit + 1, 2):
        if n % candidate == 0:
            return False
    return True


def prime_factors_with_stats(n: int) -> tuple[list[int], list[RhoPass]]:
    """Return all prime factors of n and a log of each rho pass."""
    if n == 1:
        return [], []
    if is_prime(n):
        return [n], []

    factor, steps = pollard_rho_with_retry(n)
    cofactor = n // factor
    pass_record = RhoPass(composite=n, factor=factor, cofactor=cofactor, steps=steps)

    left_factors, left_passes = prime_factors_with_stats(factor)
    right_factors, right_passes = prime_factors_with_stats(cofactor)
    return sorted(left_factors + right_factors), [pass_record, *left_passes, *right_passes]


def prime_factors(n: int) -> list[int]:
    """Return all prime factors of n, found recursively via Pollard rho."""
    factors, _ = prime_factors_with_stats(n)
    return factors


def largest_prime_factor(n: int) -> int:
    """Return the largest prime factor of n."""
    return max(prime_factors(n))


def format_factorization(factors: list[int]) -> str:
    """Join prime factors with × for display."""
    return " × ".join(f"{factor:,}" for factor in factors)


def prompt_n() -> int:
    """Ask whether to use PE3's n or enter a custom value."""
    while True:
        answer = input(f"Use n from PE3 ({PROBLEM_N:,})? [y/n]: ").strip().lower()
        if answer in {"y", "yes"}:
            return PROBLEM_N
        if answer in {"n", "no"}:
            break
        print("Please enter y or n.")

    while True:
        raw = input("Enter custom n: ").strip()
        try:
            n = int(raw)
        except ValueError:
            print("Please enter an integer.")
            continue
        if n < 2:
            print("n must be at least 2.")
            continue
        return n


def run_factorization(n: int) -> None:
    """Factor n and print full results with per-pass rho statistics."""
    factors, passes = prime_factors_with_stats(n)

    print()
    print(f"n = {n:,}")
    print()

    if passes:
        print("Pollard rho passes:")
        total_rho_steps = 0
        for index, pass_record in enumerate(passes, start=1):
            total_rho_steps += pass_record.steps
            print(
                f"  Pass {index}: {pass_record.composite:,} → "
                f"{pass_record.factor:,} × {pass_record.cofactor:,}  "
                f"({pass_record.steps:,} steps)"
            )
        print()
        print(f"Total rho steps: {total_rho_steps:,}")
        print(f"Rho passes: {len(passes)}")
    else:
        print("n is prime — no Pollard rho passes needed.")
        print()

    print(f"Full factorization: {format_factorization(factors)}")
    print(f"Largest prime factor: {max(factors):,}")


def verify_examples() -> None:
    assert largest_prime_factor(13195) == 29

    factors, passes = prime_factors_with_stats(13195)
    assert factors == [5, 7, 13, 29]
    assert all(pass_record.steps >= 0 for pass_record in passes)


def solve() -> int:
    return largest_prime_factor(PROBLEM_N)


def main() -> None:
    verify_examples()
    n = prompt_n()
    run_factorization(n)


if __name__ == "__main__":
    main()
