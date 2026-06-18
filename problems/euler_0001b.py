"""Project Euler Problem 1 (alternate) — Multiples of 3 or 5

https://projecteuler.net/problem=1

Closed-form approach: sum multiples of 3 and 5 with arithmetic-series
formulas up to the largest multiple of 15 below the limit, add the
remainder terms above that cutoff, and subtract the overlap (multiples of 15).
"""

LCM_3_AND_5 = 15


def arithmetic_series_sum(first: int, last: int, step: int) -> int:
    """Sum of first, first+step, …, last (inclusive)."""
    if last < first:
        return 0
    count = (last - first) // step + 1
    return count * (first + last) // 2


def sum_multiples_up_to(multiple: int, limit: int) -> int:
    """Sum positive multiples of `multiple` that are at most `limit`."""
    if limit < multiple:
        return 0
    last = limit - (limit % multiple)
    return arithmetic_series_sum(multiple, last, multiple)


def sum_remainder_multiples(series_end: int, limit: int) -> int:
    """Sum multiples of 3 or 5 strictly above `series_end` up to `limit`."""
    return sum(
        number
        for number in range(series_end + 1, limit + 1)
        if number % 3 == 0 or number % 5 == 0
    )


def sum_multiples_of_3_or_5_below(n: int) -> int:
    """Sum natural numbers below n that are multiples of 3 or 5."""
    limit = n - 1
    series_end = (limit // LCM_3_AND_5) * LCM_3_AND_5

    remainder = sum_remainder_multiples(series_end, limit)
    sum_of_3 = sum_multiples_up_to(3, series_end)
    sum_of_5 = sum_multiples_up_to(5, series_end)
    sum_of_15 = sum_multiples_up_to(LCM_3_AND_5, series_end)

    return remainder + sum_of_3 + sum_of_5 - sum_of_15


def verify_examples() -> None:
    assert sum_multiples_of_3_or_5_below(10) == 23


def solve() -> int:
    return sum_multiples_of_3_or_5_below(1000)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
