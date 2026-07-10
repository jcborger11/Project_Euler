"""Project Euler Problem 4 — Largest Palindrome Product

https://projecteuler.net/problem=4

A palindromic number reads the same both ways. The largest palindrome made from
the product of two 2-digit numbers is 9009 = 91 x 99.

Find the largest palindrome made from the product of two 3-digit numbers.
"""


def is_palindrome(n: int) -> bool:
    s = str(n)
    return s == s[::-1]


def largest_palindrome_from_product_of_n_digit_numbers(digits: int) -> tuple[int, int, int]:
    """Return (first, second, product) for the palindrome found by fixing the first
    factor at max and decrementing the second until their product is a palindrome."""
    first = 10**digits - 1
    for second in range(first, 0, -1):
        product = first * second
        if is_palindrome(product):
            return first, second, product
    raise ValueError(f"No palindrome product found for {digits}-digit numbers")


def verify_examples() -> None:
    _, _, product = largest_palindrome_from_product_of_n_digit_numbers(2)
    assert product == 9009


def solve() -> tuple[int, int, int]:
    return largest_palindrome_from_product_of_n_digit_numbers(3)


def main() -> None:
    verify_examples()
    first, second, product = solve()
    print(f"{first} x {second} = {product}")


if __name__ == "__main__":
    main()
