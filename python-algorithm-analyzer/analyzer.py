"""
Algorithm Complexity Analyzer
Empirically measures how algorithm runtimes grow with input size,
and visualizes the results in the terminal with ASCII charts.

Usage: python analyzer.py
"""

import time
import random
import math
from typing import Callable


# ─── Algorithms being tested ──────────────────────────────────────────────────

def linear_search(arr: list, target: int) -> int:
    """O(n) — checks every element."""
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1


def binary_search(arr: list, target: int) -> int:
    """O(log n) — requires sorted array, halves search space each step."""
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def bubble_sort(arr: list) -> list:
    """O(n²) — compare adjacent pairs, bubble largest to end."""
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def merge_sort(arr: list) -> list:
    """O(n log n) — divide, sort halves, merge."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


def sum_of_pairs(arr: list) -> int:
    """O(n²) — nested loop to find all pairs."""
    total = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            total += arr[i] + arr[j]
    return total


def fibonacci_recursive(n: int) -> int:
    """O(2^n) — exponential, recomputes many subproblems."""
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_iterative(n: int) -> int:
    """O(n) — linear, much faster."""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# ─── Measurement tools ────────────────────────────────────────────────────────

def measure_time(func: Callable, *args) -> float:
    """Returns execution time in milliseconds."""
    start = time.perf_counter()
    func(*args)
    return (time.perf_counter() - start) * 1000  # ms


def run_experiment(name: str, func: Callable, sizes: list[int],
                   gen_input: Callable) -> dict:
    """
    Measure function runtime across different input sizes.
    Returns results dict with sizes and times.
    """
    times = []
    for n in sizes:
        inp = gen_input(n)
        # Average over 3 runs to reduce noise
        avg_time = sum(measure_time(func, inp) for _ in range(3)) / 3
        times.append(avg_time)
    return {"name": name, "sizes": sizes, "times": times}


# ─── ASCII visualization ──────────────────────────────────────────────────────

def ascii_bar_chart(results: list[dict], title: str) -> None:
    """Print a simple ASCII bar chart in the terminal."""
    max_bar = 40
    print(f"\n{'─' * 60}")
    print(f"  📊 {title}")
    print(f"{'─' * 60}")

    for exp in results:
        print(f"\n  {exp['name']}")
        max_time = max(exp['times']) if exp['times'] else 1
        for size, t in zip(exp['sizes'], exp['times']):
            bar_len = int((t / max_time) * max_bar)
            bar = "█" * bar_len
            print(f"    n={size:<6} | {bar:<{max_bar}} | {t:.3f} ms")


def predict_complexity(times: list[float], sizes: list[int]) -> str:
    """
    Try to guess the complexity class by comparing growth ratios.
    When input doubles (2x), how much does time grow?
    - O(1):       ~1x
    - O(log n):   ~1.x  (tiny increase)
    - O(n):       ~2x
    - O(n log n): ~2.x
    - O(n²):      ~4x
    - O(2^n):     exponential
    """
    if len(times) < 2:
        return "unknown"

    ratios = []
    for i in range(1, len(times)):
        if times[i - 1] > 0.001:  # avoid division by near-zero
            size_ratio = sizes[i] / sizes[i - 1]
            if size_ratio == 2:
                ratios.append(times[i] / times[i - 1])

    if not ratios:
        return "unable to determine"

    avg_ratio = sum(ratios) / len(ratios)

    if avg_ratio < 1.1:   return "O(1) — constant"
    if avg_ratio < 1.5:   return "O(log n) — logarithmic"
    if avg_ratio < 2.5:   return "O(n) — linear"
    if avg_ratio < 3.5:   return "O(n log n) — linearithmic"
    if avg_ratio < 6.0:   return "O(n²) — quadratic"
    return "O(2^n) or worse — exponential"


# ─── Main experiments ─────────────────────────────────────────────────────────

def main():
    print("╔══════════════════════════════════════════════════════╗")
    print("║         Algorithm Complexity Analyzer                ║")
    print("║  Measures how runtimes grow with input size          ║")
    print("╚══════════════════════════════════════════════════════╝")

    # ── Experiment 1: Search algorithms ──────────────────────────
    search_sizes = [1000, 2000, 4000, 8000, 16000]

    def sorted_arr(n): return list(range(n))
    def worst_case_target(n): return -1  # target not found → worst case

    linear_results = run_experiment(
        "Linear Search O(n)",
        lambda arr: linear_search(arr, -1),
        search_sizes,
        sorted_arr,
    )
    binary_results = run_experiment(
        "Binary Search O(log n)",
        lambda arr: binary_search(arr, -1),
        search_sizes,
        sorted_arr,
    )
    ascii_bar_chart([linear_results, binary_results], "Search Algorithms Comparison")

    print("\n  Predicted complexities:")
    for r in [linear_results, binary_results]:
        pred = predict_complexity(r["times"], r["sizes"])
        print(f"    {r['name']}: {pred}")

    # ── Experiment 2: Sorting algorithms ─────────────────────────
    sort_sizes = [200, 400, 800, 1600]
    random_arr = lambda n: random.sample(range(n * 10), n)

    bubble_results = run_experiment("Bubble Sort O(n²)", bubble_sort, sort_sizes, random_arr)
    merge_results  = run_experiment("Merge Sort O(n log n)", merge_sort, sort_sizes, random_arr)
    ascii_bar_chart([bubble_results, merge_results], "Sorting Algorithms Comparison")

    print("\n  Predicted complexities:")
    for r in [bubble_results, merge_results]:
        pred = predict_complexity(r["times"], r["sizes"])
        print(f"    {r['name']}: {pred}")

    # ── Experiment 3: Fibonacci comparison ───────────────────────
    fib_sizes_exp = [10, 12, 14, 16, 18, 20]
    fib_sizes_iter = [1000, 2000, 4000, 8000]

    fib_exp_results  = run_experiment("Fibonacci Recursive O(2^n)", fibonacci_recursive,
                                      fib_sizes_exp, lambda n: n)
    fib_iter_results = run_experiment("Fibonacci Iterative O(n)", fibonacci_iterative,
                                      fib_sizes_iter, lambda n: n)

    print("\n\n─────────────────────────────────────────────────────────")
    print("  ⚡ Fibonacci: Recursive vs Iterative")
    print("─────────────────────────────────────────────────────────")
    print(f"\n  Recursive — grows EXPONENTIALLY:")
    for n, t in zip(fib_sizes_exp, fib_exp_results["times"]):
        print(f"    fib({n:<3}) = {fibonacci_recursive(n):<8} | {t:.4f} ms")

    print(f"\n  Iterative — grows LINEARLY:")
    for n, t in zip(fib_sizes_iter, fib_iter_results["times"]):
        print(f"    fib({n:<5}) | {t:.4f} ms")

    print("\n\n  Key insight: for fib(30), recursive ≈ billions of calls,")
    print("  iterative ≈ 30 simple additions. Same result, wildly different cost.\n")


if __name__ == "__main__":
    main()
