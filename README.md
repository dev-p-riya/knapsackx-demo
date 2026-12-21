# KnapsackX Demo

[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-unittest-brightgreen.svg)](#running-the-tests)

An interactive demo of the **0/1 knapsack problem** — pack items of given
value and weight into a backpack of fixed capacity to maximise total value,
taking each item whole or not at all — racing three algorithms against each
other:

| Method | Idea | Optimal? | Complexity |
|---|---|---|---|
| Greedy (0/1) | Take best value/weight first, skip what doesn't fit | No — fast but can miss the best combination | O(n log n) |
| Dynamic programming | Fill a table over items × capacity | Yes | O(n · capacity) time & memory |
| Branch & bound | Search take/skip branches, prune with a fractional-relaxation upper bound | Yes | Exponential worst case, heavily pruned in practice |

**Live demo:** https://dev-p-riya.github.io/knapsackx-demo.html
(companion project: [KnapsackX](https://github.com/dev-p-riya/KnapsackX),
live at https://dev-p-riya.github.io/knapsackx.html)

## Try it

**In the browser** — open the live demo above, or just open
[`index.html`](index.html) locally. It is a single self-contained file:
no build step, no external scripts, sounds or trackers, so it works
offline. Generate random loot (3–30 items), set the capacity, and pack —
or load the classic textbook example.

**In Python** — the same comparison as a script (standard library only;
`colorama` is optional and only adds colour):

```bash
git clone https://github.com/dev-p-riya/knapsackx-demo.git
cd knapsackx-demo
python knapsack.py          # Windows: py knapsack.py
```

```
Classic textbook instance
Items:  3    Capacity:  50

Method               |   Value    |   Time (s)   |  Optimal?
----------------------------------------------------------------------
Greedy (0/1)         |    160     |   0.000006 |     No
DP                   |    220     |   0.000018 |    Yes
Branch & Bound       |    220     |   0.000024 |    Yes
```

(Timings vary by machine. The script also runs seeded 15- and 30-item
instances, where DP and branch & bound again agree on the optimum.)

## Why greedy loses the classic example

Items `(value, weight)` = `(60, 10)`, `(100, 20)`, `(120, 30)`, capacity 50.
Greedy by value/weight takes the first two items (value 160, weight 30) and
then cannot fit the third. The optimum skips the first item and takes the
last two: value **220**, weight exactly 50. That gap — committing early
without looking ahead — is exactly what DP and branch & bound avoid.

> Note: this demo is strictly 0/1. A *fractional* greedy (allowed to split
> the last item) would score 240 on this instance, but that is an upper
> bound, not a real packing. See the companion
> [KnapsackX](https://github.com/dev-p-riya/KnapsackX) repo for that variant.

## Using the Python solvers

```python
from knapsack import run_greedy, run_dp, run_bb

items = [(60, 10), (100, 20), (120, 30)]  # (value, weight)
capacity = 50

print(run_greedy(items, capacity))  # (160, seconds)
print(run_dp(items, capacity))      # (220, seconds)
print(run_bb(items, capacity))      # (220, seconds)
```

Importing `knapsack` has no side effects. Inputs are validated: weights
must be positive integers, values non-negative integers, capacity a
non-negative integer — violations raise `TypeError`/`ValueError`.

Optional coloured output:

**Linux / macOS**

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running the tests

```bash
python -m unittest discover -s tests -v
```

Checks the known optimum on the classic instance, DP/branch-&-bound
agreement (and greedy never beating them) on 60 seeded random instances,
edge cases, and input validation.

## Project structure

```
index.html       interactive browser demo (single file, no dependencies)
knapsack.py      Python solvers + comparison script
tests/           unittest suite
```

## Limitations

- Integer values, weights and capacity only (DP indexes by capacity).
- The browser demo caps items at 30 and capacity at 800 to keep DP and
  branch & bound instant; branch & bound is exponential in the worst case.
- Timings in the browser and script are single-run wall-clock readings —
  fine for a demo, not a rigorous benchmark (see KnapsackX for that).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

[MIT](LICENSE) © dev-p-riya
