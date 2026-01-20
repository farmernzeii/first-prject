"""
Simple multiplication-only calculator (CLI).

Usage examples:
  python multiply_calculator.py
  Enter numbers to multiply (e.g., 2 3 4 or 2*3*4), or 'q' to quit: 2 3 4
  Product: 24

Accepts integers and floats, supports separators: space, comma, or '*'.
"""
from __future__ import annotations

import re
import sys
from functools import reduce
from operator import mul
from typing import Iterable, List


NUMBER_RE = re.compile(r"[+-]?\d+(?:\.\d+)?")


def parse_numbers(s: str) -> List[float]:
    """Return a list of floats found in the input string.

    Accepts inputs like: '2 3 4', '2,3,4', '2*3*4', or '2 * 3 * 4'.
    Raises ValueError if no numbers are found.
    """
    found = NUMBER_RE.findall(s)
    if not found:
        raise ValueError("No numbers found in input")
    return [float(x) for x in found]


def multiply_numbers(nums: Iterable[float]) -> float:
    """Return the product of the iterable of numbers."""
    nums = list(nums)
    if not nums:
        return 0.0
    return reduce(mul, nums, 1.0)


def main() -> int:
    print("Multiplication-only calculator")
    print("Enter numbers separated by spaces, commas or '*'. Type 'q' to quit.")

    while True:
        try:
            s = input("\nEnter numbers (or 'q' to quit): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()  # newline
            break

        if not s:
            continue
        if s.lower() in {"q", "quit", "exit"}:
            break

        try:
            nums = parse_numbers(s)
        except ValueError:
            print("No valid numbers detected. Try: 2 3 4  or 2*3*4")
            continue

        product = multiply_numbers(nums)
        # Display integers without trailing .0 when appropriate
        if all(float(x).is_integer() for x in nums) and float(product).is_integer():
            print(f"Product: {int(product)}")
        else:
            print(f"Product: {product}")

    print("Goodbye")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
