"""Project Euler Problem 8 — Largest Product in a Series

https://projecteuler.net/problem=8

The four adjacent digits in the 1000-digit number that have the greatest
product are 9 × 9 × 8 × 9 = 5832.

Find the thirteen adjacent digits in the 1000-digit number that have the
greatest product. What is the value of this product?
"""

from math import log

# 1000-digit number from the problem page.
DIGITS = (
    "73167176531330624919225119674426574742355349194934969835203127745063"
    "26239578318016984801869478851843858615607891129494954595017379583319"
    "52853208805511125406987471585238630507156932909632952274430435576689"
    "66489504452445231617318564030987111217223831136222989342338030813533"
    "62766142828064444866452387493035890729629049156044077239071381051585"
    "9307960866701724271218839987979087922749219016997208880937766572733"
    "30010533678812202354218097512545405947522435258490771167055601360483"
    "95864467063244157221553975369781797784617406495514929086256932197846"
    "86224828397224137565705605749026140797296865241453510047482166370484"
    "40319989000889524345065854122758866688116427171479924442928230863465"
    "67481391912316282458617866458359124566529476545682848912883142607690"
    "04224219022671055626321111109370544217506941658960408071984038509624"
    "55444362981230987879927244284909188845801561660979191338754992005240"
    "63689912560717606058861164671094050775410022569831552000559357297257"
    "1636269561882670428252483600823257530420752963450"
)

WINDOW_SIZE = 13


def digit_logs(digits: str) -> list[float]:
    """Return log(d) for each digit; log(0) is treated as -inf."""
    return [log(int(ch)) if ch != "0" else float("-inf") for ch in digits]


def best_log_window_start(logs: list[float], window_size: int) -> int:
    """Slide a window over logs; return the start index of the maximum sum.

    When a zero would enter the window, jump so the window starts just after it.
    """
    n = len(logs)
    if n < window_size:
        raise ValueError(f"Need at least {window_size} digits, got {n}")

    neg_inf = float("-inf")
    best_sum = neg_inf
    best_start = 0
    start = 0

    while start <= n - window_size:
        # Land on a zero-free window (skip past any zero already inside).
        zero_at = next(
            (i for i in range(start, start + window_size) if logs[i] == neg_inf),
            None,
        )
        if zero_at is not None:
            start = zero_at + 1
            continue

        window_sum = sum(logs[start : start + window_size])
        if window_sum > best_sum:
            best_sum = window_sum
            best_start = start

        # Slide one step at a time until a zero enters (or we run out).
        while start + 1 <= n - window_size:
            incoming = logs[start + window_size]
            if incoming == neg_inf:
                start = start + window_size + 1
                break
            window_sum = window_sum - logs[start] + incoming
            start += 1
            if window_sum > best_sum:
                best_sum = window_sum
                best_start = start
        else:
            break

    if best_sum == neg_inf:
        raise ValueError("No zero-free window found")
    return best_start


def product_of_window(digits: str, start: int, window_size: int) -> int:
    product = 1
    for ch in digits[start : start + window_size]:
        product *= int(ch)
    return product


def largest_adjacent_product(digits: str, window_size: int = WINDOW_SIZE) -> int:
    logs = digit_logs(digits)
    start = best_log_window_start(logs, window_size)
    return product_of_window(digits, start, window_size)


def verify_examples() -> None:
    assert largest_adjacent_product(DIGITS, window_size=4) == 5832


def solve() -> int:
    return largest_adjacent_product(DIGITS, window_size=WINDOW_SIZE)


def main() -> None:
    verify_examples()
    print(solve())


if __name__ == "__main__":
    main()
