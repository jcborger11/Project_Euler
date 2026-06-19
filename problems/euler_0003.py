"""Project Euler Problem 3 — Largest Prime Factor

https://projecteuler.net/problem=3

The prime factors of 13195 are 5, 7, 13 and 29.

What is the largest prime factor of the number 600851475143?
"""


def largest_prime_factor(n: int) -> int:
    """Return the largest prime factor of n."""
    current = n

    while True:
        for candidate in range(2, current + 1):
            if current % candidate != 0:
                continue
            if candidate == current:
                return current
            current //= candidate
            break


def verify_examples() -> None:
    assert largest_prime_factor(13195) == 29


def solve() -> int:
    return largest_prime_factor(600851475143)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
