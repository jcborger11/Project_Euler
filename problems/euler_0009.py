"""Project Euler Problem 9 — Special Pythagorean Triplet

https://projecteuler.net/problem=9

A Pythagorean triplet is a set of three natural numbers, a < b < c, for which
a² + b² = c². For example, 3² + 4² = 9 + 16 = 25 = 5².

There exists exactly one Pythagorean triplet for which a + b + c = 1000.
Find the product a × b × c.
"""


def verify_examples() -> None:
    assert 3**2 + 4**2 == 5**2


def solve() -> int:
    raise NotImplementedError


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
