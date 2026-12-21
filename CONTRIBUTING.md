# Contributing to KnapsackX Demo

Thanks for your interest! This is a small educational demo comparing
knapsack algorithms in the browser and in Python.

## Getting set up

```bash
git clone https://github.com/dev-p-riya/knapsackx-demo.git
cd knapsackx-demo
python -m unittest discover -s tests -v   # Python solvers
# Browser demo: just open index.html - no build step, no dependencies.
```

## Guidelines

- **Keep `index.html` a single self-contained file.** No CDN scripts,
  external sounds, fonts or trackers; it must work offline by double-click.
- **Keep the Python and JavaScript solvers in agreement.** If you change an
  algorithm in one, change it in the other, and keep DP == branch & bound
  on the classic instance (220) and random instances.
- **Stay honest about optimality.** Greedy is 0/1 here and must never be
  presented as optimal when it misses; do not quietly switch it to the
  fractional variant (that lives in the KnapsackX repo).
- **Validate inputs** in the Python solvers (`TypeError`/`ValueError` with
  clear messages) and clamp/validate UI inputs in the browser demo.
- Run the test suite before opening a pull request and describe the change.

## Reporting bugs

Open an issue with the items, capacity, expected value and actual value —
or, for the browser demo, the steps to reproduce.
