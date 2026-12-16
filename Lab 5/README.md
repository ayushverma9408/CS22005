# Lab 5 — Descriptive Statistics

This lab calculates statistical measures for sample datasets.

## Files

| File | Status / purpose |
|---|---|
| `statsB.py` | Implemented: computes mean, median, population standard deviation, minimum and maximum for marks, temperatures and sales |
| `examdata.py` | Empty placeholder in the current repository |
| `statsA.py` | Empty placeholder in the current repository |

The two empty files are intentionally retained. Their original question statements or intended contents are not available in the current source files, so no replacement program has been invented.

## How to run

```bash
python "Lab 5/statsB.py"
```

## Concepts to understand

- **Mean:** sum of observations divided by the number of observations.
- **Median:** middle value after sorting; for an even number of observations, the mean of the two middle values.
- **Variance:** average squared deviation from the mean.
- **Standard deviation:** square root of variance.
- **Minimum / maximum:** smallest and largest observations.

## Complexity notes

For (n) observations, the implementation uses (O(n)) time for mean and standard deviation, (O(n\log n)) time to sort for the median, and (O(n)) auxiliary space for the sorted copy.

The program divides by (n), so each dataset must be non-empty. Its standard deviation calculation uses population variance (division by (n)), not sample variance (division by (n-1)).

## Viva preparation

1. Differentiate mean, median and mode.
2. Why must data be sorted to find the median in this implementation?
3. What is the difference between population and sample variance?
4. What does standard deviation tell us about a dataset?
5. What happens if the dataset is empty?
