# Lab 5 — Statistics and Matrix Operations (Q9–Q10)

This guide explains the mathematics and Python syntax from the beginning. Q9 calculates summary statistics with and without NumPy. Q10 performs matrix operations with and without NumPy.

## Visual learning map

**Q9 — Descriptive statistics:** one dataset can be summarized using several different measures.

```mermaid
flowchart TD
    A[Numeric dataset] --> B[Sort values]
    B --> C[Mean and median]
    B --> D[Minimum and maximum]
    A --> E[Variance]
    E --> F[Standard deviation]
    C --> G[Summary report]
    D --> G
    F --> G
```

**Q10 — Matrix multiplication:** each output cell is the dot product of one row from A and one column from B.

```mermaid
flowchart LR
    A[Matrix A: m by n] --> C[Multiply compatible row and column]
    B[Matrix B: n by p] --> C
    C --> D[Result matrix: m by p]
```


## Q9 — Descriptive statistics

### 1. What are statistics?

Statistics help us describe a collection of numbers. Instead of looking at every mark, temperature or sale separately, we calculate a few values that summarize the dataset.

The program uses three datasets:
- student marks,
- temperatures,
- sales.

The same five statistics are calculated for each dataset.

### 2. Mean (average)

Add all values and divide by how many values there are.

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i$$

Example: values 2, 4, 6.

$$\bar{x}=\frac{2+4+6}{3}=4.$$

In manual Python:
~~~python
total = 0
for x in data:
    total += x
mean = total / len(data)
~~~

- total starts at zero.
- the loop visits each value.
- += adds the current value to total.
- len(data) gives the number of values.

With NumPy: np.mean(data).

### 3. Median (middle value)

The median is the middle value after sorting.

Example with an odd count:
- Sorted data: 2, 5, 9
- Median = 5.

Example with an even count:
- Sorted data: 2, 4, 8, 10
- $\operatorname{Median}=\frac{4+8}{2}=6.$

That is why the manual program checks n % 2:
- remainder 1 means odd count; choose the middle element.
- remainder 0 means even count; average the two middle elements.

Python indexes begin at zero, so the middle positions are calculated using n // 2.

With NumPy: np.median(data).

### 4. Variance and standard deviation

These measure how spread out the values are.

1. Find the mean.
2. Subtract the mean from each value.
3. Square each difference (so negative and positive differences do not cancel).
4. Average the squared differences to get variance.
5. Take the square root of variance to get standard deviation.

For population data:

$$\sigma^2=\frac{1}{n}\sum_{i=1}^{n}(x_i-\mu)^2$$

$$\sigma=\sqrt{\sigma^2}$$

The manual program uses variance **n** in the denominator. NumPy's default np.std() also uses population standard deviation (ddof=0).

Sample variance is different: it divides by $n-1$ instead of $n$:

$s^2=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2$ Do not confuse the two formulas.

### 5. Minimum and maximum

- Minimum is the smallest value: min(data) or np.min(data).
- Maximum is the largest value: max(data) or np.max(data).

### 6. NumPy versus manual implementation

| Task | Manual Python | NumPy |
|---|---|---|
| Convert to array | Not needed | np.array(data) |
| Mean | Loop and divide | np.mean(data) |
| Median | Sort and inspect middle | np.median(data) |
| Population standard deviation | Variance formula + square root | np.std(data) |
| Minimum | min(data) | np.min(data) |
| Maximum | max(data) | np.max(data) |

Both programs use the same input datasets and population standard deviation, so their results should agree apart from tiny floating-point display differences.

### 7. Complexity

- Mean, standard deviation, minimum and maximum: $O(n)$.
- Median in the manual implementation: $O(n\log n)$, because sorting is used.
- The programs need $O(n)$ storage for the dataset/ordered copy.

---

## Q10 — Matrix operations with and without NumPy

### 1. What is a matrix?

A matrix is a rectangular arrangement of numbers in rows and columns.

Example:

~~~text
A =  1  2
     3  4
~~~

This matrix has 2 rows and 2 columns, so its order is 2 × 2.

The programs let you enter two matrices, A and B, and calculate addition, subtraction, multiplication and transpose whenever the dimensions allow it.

### 2. Matrix addition and subtraction

Addition and subtraction are done position by position.

They are possible only when both matrices have the same number of rows and columns.

Example:

~~~text
A = 1  2       B = 5  6
    3  4           7  8

A + B = 6  8
        10 12

A - B = -4 -4
        -4 -4
~~~

Manual code uses nested loops: the outer loop selects a row and the inner loop selects a column.

NumPy can do the same operation directly with a + b and a - b.

### 3. Matrix multiplication

For $A$ of order $r\times k$ and $B$ of order $k\times c$, multiplication is possible because the number of columns in $A$ equals the number of rows in $B$.

The resulting matrix has order $r\times c$.

Each result cell is calculated by multiplying one row of A with one column of B and adding the products.

Example:

~~~text
A = 1  2       B = 5  6
    3  4           7  8

A × B = 19 22
        43 50
~~~

Top-left cell: $1\times5+2\times7=19$.

The manual implementation uses three loops:
1. choose a row of A,
2. choose a column of B,
3. multiply matching entries and add them.

NumPy uses a @ b (matrix multiplication). Do not confuse this with a * b, which is element-wise multiplication when shapes match.

### 4. Transpose

Transpose swaps rows and columns.

~~~text
A = 1  2  3       A transpose = 1  4
    4  5  6                    2  5
                               3  6
~~~

In NumPy, a.T gives the transpose. In the manual version, the program constructs each new row from one old column.

A matrix of order $r\times c$ becomes $c\times r$ after transposition.

### 5. NumPy and manual versions

**Manual version:** stores a matrix as a list of lists. The outer list represents rows; each inner list stores the values in one row.

**NumPy version:** stores values in a NumPy array and uses array operations such as +, -, @ and .T.

The mathematical dimension rules are identical in both versions.

### 6. Complexity

For A (r × k) and B (k × c):
- Addition/subtraction: $O(rc)$, when dimensions match.
- Transpose: $O(rc)$ for an $r\times c$ matrix.
- Multiplication: $O(rkc)$ using the standard three-loop algorithm.

### 7. Common mistakes

- Trying to add matrices with different orders.
- Multiplying A and B when columns of A do not equal rows of B.
- Using element-wise * instead of matrix multiplication @ in NumPy.
- Forgetting Python list indexes start at zero.
- Entering too few or too many values in a matrix row.

---

## Viva preparation — with answers

1. **What is mean?** Sum of all observations divided by the number of observations.
2. **What is median?** The middle value after sorting; for an even count, average the two middle values.
3. **What is standard deviation?** A measure of how spread out values are around the mean.
4. **What is variance?** The average squared distance from the mean for a population.
5. **Population versus sample standard deviation?** Population divides squared differences by n; sample standard deviation uses n−1.
6. **What does np.mean() do?** Calculates the arithmetic mean.
7. **What does np.std() use by default?** Population standard deviation (ddof=0).
8. **What is a matrix's order?** Its number of rows × number of columns.
9. **When can matrices be added?** When they have the same dimensions.
10. **When can A × B be calculated?** When columns of A equal rows of B.
11. **What is the order of the product?** If A is r × k and B is k × c, the result is r × c.
12. **What is transpose?** An operation that changes rows into columns and columns into rows.
13. **What does a.T mean?** The transpose of NumPy array a.
14. **Difference between a * b and a @ b?** * is element-wise multiplication; @ is matrix multiplication.
15. **Why are three loops used in manual matrix multiplication?** To select each result row, each result column, and sum the products for that cell.

## How to run

~~~bash
python "Lab 5/9-statistics-numpy.py"
python "Lab 5/9-statistics-manual.py"
python "Lab 5/10-matrix-operations-numpy.py"
python "Lab 5/10-matrix-operations-manual.py"
~~~

Install NumPy for the two NumPy versions:

~~~bash
python -m pip install numpy
~~~

The manual implementations use only the Python standard library.
