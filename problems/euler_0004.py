"""Project Euler Problem 4 — Largest Palindrome Product

https://projecteuler.net/problem=4

A palindromic number reads the same both ways. The largest palindrome made from
the product of two 2-digit numbers is 9009 = 91 x 99.

Find the largest palindrome made from the product of two 3-digit numbers.
"""


def largest_palindrome_from_product_of_n_digit_numbers(digits: int) -> int:
    """Return the largest palindrome that is the product of two n-digit numbers."""
    raise NotImplementedError


def verify_examples() -> None:
    assert largest_palindrome_from_product_of_n_digit_numbers(2) == 9009


def solve() -> int:
    return largest_palindrome_from_product_of_n_digit_numbers(3)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
