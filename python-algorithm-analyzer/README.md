# 📈 Algorithm Complexity Analyzer — Python

A tool that **empirically measures** how algorithm runtimes grow with input size, predicts Big-O complexity, and visualizes results with ASCII charts in your terminal.

## 🔬 What It Does

Runs algorithms on increasingly large inputs and measures how execution time grows. Then compares the growth pattern to known complexity classes (O(n), O(n²), etc.) to guess Big-O automatically.

## 🧮 Algorithms Analyzed

### Search
| Algorithm | Complexity | How it works |
|-----------|-----------|------|
| Linear Search | O(n) | Checks every element |
| Binary Search | O(log n) | Halves search space each step |

### Sort
| Algorithm | Complexity | How it works |
|-----------|-----------|------|
| Bubble Sort | O(n²) | Compare adjacent pairs |
| Merge Sort | O(n log n) | Divide, sort, merge |

### Fibonacci (Classic comparison!)
| Version | Complexity | Notes |
|---------|-----------|-------|
| Recursive | O(2^n) | Recomputes subproblems — terribly slow |
| Iterative | O(n) | Simple loop — blazing fast |

## ▶️ How to Run

```bash
git clone https://github.com/YOUR_USERNAME/python-algorithm-analyzer.git
cd python-algorithm-analyzer

# No dependencies needed — pure Python!
python analyzer.py
```

## 📊 Sample Output
```
──────────────────────────────────────────────────────────
  📊 Search Algorithms Comparison
──────────────────────────────────────────────────────────

  Linear Search O(n)
    n=1000   | ████████████████████               | 0.041 ms
    n=2000   | ████████████████████████████████   | 0.081 ms
    n=4000   | ████████████████████████████████████████ | 0.163 ms

  Binary Search O(log n)
    n=1000   | ██                                 | 0.002 ms
    n=2000   | ██                                 | 0.002 ms
    n=4000   | ██                                 | 0.003 ms

  Predicted: Linear Search → O(n) — linear
  Predicted: Binary Search → O(log n) — logarithmic
```

## 📚 What I Learned
- Empirical vs theoretical complexity analysis
- How doubling input size exposes Big-O class (2x input → 2x time = O(n), 4x time = O(n²))
- Why exponential algorithms become unusable very quickly
- `time.perf_counter()` for high-precision timing
- How to detect complexity class from growth ratios
