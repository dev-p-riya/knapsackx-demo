"""KnapsackX demo (Python companion to index.html).

Compares three solvers for the **0/1 knapsack problem** -- each item is
taken whole or not at all -- on a classic textbook instance plus two seeded
random instances:

* ``run_greedy`` -- greedy by value/weight, whole items only. Fast, but not
  guaranteed optimal.
* ``run_dp`` -- dynamic programming. Always optimal; O(n * capacity).
* ``run_bb`` -- branch & bound with a fractional-relaxation upper bound,
  pruning both the take and skip branches. Always optimal; exponential in
  the worst case, fast in practice on these sizes.

Items are ``(value, weight)`` pairs of positive integers; capacity is a
non-negative integer. Each ``run_*`` function returns ``(best_value,
seconds)`` and validates its input.

Importing this module has no side effects; the comparison table only prints
when run as a script::

    python knapsack.py

``colorama`` is optional: output is coloured when it is installed and plain
otherwise. The browser version of this demo is the single self-contained
``index.html`` in this repository (no external assets).
"""

from __future__ import annotations

import random
import time
from typing import List, Sequence, Tuple

try:  # Optional colour output.
    from colorama import Fore, Style, init as _colorama_init

    _colorama_init(autoreset=True)
except ImportError:  # pragma: no cover - depends on environment

    class _NoColour:
        def __getattr__(self, _name):
            return ""

    Fore = Style = _NoColour()  # type: ignore[assignment]

Item = Tuple[int, int]  # (value, weight)


def _validate(items: Sequence[Item], capacity: int) -> None:
    if isinstance(capacity, bool) or not isinstance(capacity, int):
        raise TypeError("capacity must be an integer")
    if capacity < 0:
        raise ValueError("capacity must be >= 0")
    for i, item in enumerate(items):
        try:
            value, weight = item
        except (TypeError, ValueError) as exc:
            raise TypeError(f"items[{i}] must be a (value, weight) pair") from exc
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"items[{i}] value must be an integer, got {value!r}")
        if isinstance(weight, bool) or not isinstance(weight, int):
            raise TypeError(f"items[{i}] weight must be an integer, got {weight!r}")
        if weight <= 0:
            raise ValueError(f"items[{i}] weight must be > 0, got {weight}")
        if value < 0:
            raise ValueError(f"items[{i}] value must be >= 0, got {value}")


def _by_density(items: Sequence[Item]) -> List[Item]:
    return sorted(items, key=lambda x: x[0] / x[1], reverse=True)


def run_greedy(items: Sequence[Item], capacity: int) -> Tuple[int, float]:
    """0/1 greedy by value/weight. Returns ``(value, seconds)``."""
    _validate(items, capacity)
    start = time.perf_counter()
    current_weight = current_value = 0
    for value, weight in _by_density(items):
        if current_weight + weight <= capacity:
            current_weight += weight
            current_value += value
    return current_value, time.perf_counter() - start


def run_dp(items: Sequence[Item], capacity: int) -> Tuple[int, float]:
    """Dynamic programming (exact). Returns ``(optimal_value, seconds)``."""
    _validate(items, capacity)
    start = time.perf_counter()
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        value, weight = items[i - 1]
        row, prev = dp[i], dp[i - 1]
        for w in range(capacity + 1):
            row[w] = prev[w]
            if weight <= w:
                take = prev[w - weight] + value
                if take > row[w]:
                    row[w] = take
    return dp[n][capacity], time.perf_counter() - start


def run_bb(items: Sequence[Item], capacity: int) -> Tuple[int, float]:
    """Branch & bound (exact). Returns ``(optimal_value, seconds)``.

    Items are considered in value/weight order. At every node the
    fractional-relaxation bound for the remaining items is checked before
    branching, so both the take and the skip branch are pruned as soon as
    they cannot beat the best value found so far.
    """
    _validate(items, capacity)
    start = time.perf_counter()
    ordered = _by_density(items)
    n = len(ordered)
    best_value = 0

    def bound(remaining: int, start_index: int) -> float:
        """Fractional-knapsack value of items[start_index:] within remaining."""
        total = 0.0
        space = remaining
        for i in range(start_index, n):
            value, weight = ordered[i]
            if weight <= space:
                total += value
                space -= weight
            else:
                total += value * (space / weight)
                break
        return total

    def search(index: int, current_value: int, current_weight: int) -> None:
        nonlocal best_value
        if current_value > best_value:
            best_value = current_value
        if index == n:
            return
        # Prune: even the fractional completion cannot beat the incumbent.
        if current_value + bound(capacity - current_weight, index) <= best_value:
            return
        value, weight = ordered[index]
        if current_weight + weight <= capacity:  # take branch
            search(index + 1, current_value + value, current_weight + weight)
        search(index + 1, current_value, current_weight)  # skip branch

    search(0, 0, 0)
    return best_value, time.perf_counter() - start


CLASSIC_ITEMS: List[Item] = [(60, 10), (100, 20), (120, 30)]
CLASSIC_CAPACITY = 50  # optimum 220 (items 2+3); 0/1 greedy gets 160


def _random_items(n: int, seed: int = 42) -> List[Item]:
    rng = random.Random(seed)
    return [(rng.randint(10, 200), rng.randint(5, 80)) for _ in range(n)]


def compare(name: str, items: List[Item], capacity: int) -> None:
    print(f"\n{Fore.CYAN}{name}{Style.RESET_ALL}")
    print("-" * 70)
    print(f"Items: {len(items):2d}    Capacity: {capacity:3d}\n")
    greedy_value, greedy_time = run_greedy(items, capacity)
    dp_value, dp_time = run_dp(items, capacity)
    bb_value, bb_time = run_bb(items, capacity)
    assert dp_value == bb_value, "DP and branch & bound must agree"

    header = f"{'Method':<20} | {'Value':^10} | {'Time (s)':^12} | {'Optimal?':^10}"
    print(Fore.CYAN + header + Style.RESET_ALL)
    print("-" * 70)
    for method, value, seconds in (
        ("Greedy (0/1)", greedy_value, greedy_time),
        ("DP", dp_value, dp_time),
        ("Branch & Bound", bb_value, bb_time),
    ):
        optimal = "Yes" if value == dp_value else "No"
        print(f"{method:<20} | {value:^10} | {seconds:>10.6f} | {optimal:^10}")
    print("-" * 70)


def main() -> None:
    print("\n" + Fore.YELLOW + "KNAPSACKX: GREEDY vs DP vs BRANCH & BOUND" + Style.RESET_ALL)
    print("=" * 70)
    compare("Classic textbook instance", CLASSIC_ITEMS, CLASSIC_CAPACITY)
    compare("Medium - 15 items (seed 42)", _random_items(15), 150)
    compare("Larger - 30 items (seed 42)", _random_items(30), 400)


if __name__ == "__main__":
    main()
