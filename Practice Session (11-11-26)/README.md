# CTP Practice Session — 11 November 2026

> A separate practice session conducted after the regular lab sequence. These questions are **not** numbered as Lab 13; the original Q1–Q6 numbering from the practice sheet is preserved.

This folder contains six individual Python solutions and this guide. The explanations follow the exact tasks in the two-page practice sheet dated 11/11/26.

## Folder contents

| File | Question | Main concepts |
|---|---|---|
| [Q1_armstrong_numbers.py](Q1_armstrong_numbers.py) | Armstrong numbers from 1 to 10000 and their count | Functions, digit processing, loops |
| [Q2_palindromic_primes.py](Q2_palindromic_primes.py) | Prime numbers below 200 that are palindromes | Functions, primality, strings |
| [Q3_counting_words.py](Q3_counting_words.py) | Word totals, unique words, frequencies and word properties | Strings, regular expressions, dictionaries |
| [Q4_linear_equations_numpy.py](Q4_linear_equations_numpy.py) | Solve a linear system and analyse student marks | NumPy arrays, linear algebra, axes |
| [Q5_products_sqlite.py](Q5_products_sqlite.py) | Product table update/delete/reports/top two | SQLite, SQL, parameterized queries |
| [Q6_rainfall_charts.py](Q6_rainfall_charts.py) | Monthly rainfall line and bar charts | Matplotlib, averages, subplots |

## Setup and running

Python 3.10+ is recommended. Install the packages needed by Q4 and Q6:

```bash
python -m pip install numpy matplotlib
```

SQLite (`sqlite3`), `re`, and `pathlib` are part of Python's standard library.

Run one question at a time from the repository root:

```bash
python "CTP Practice Session (11-11-26)/Q1_armstrong_numbers.py"
python "CTP Practice Session (11-11-26)/Q2_palindromic_primes.py"
python "CTP Practice Session (11-11-26)/Q3_counting_words.py"
python "CTP Practice Session (11-11-26)/Q4_linear_equations_numpy.py"
python "CTP Practice Session (11-11-26)/Q5_products_sqlite.py"
python "CTP Practice Session (11-11-26)/Q6_rainfall_charts.py"
```

---

# Q1 — Armstrong Numbers

**Task from the sheet:** Write `is_armstrong(n)`. The number of digits must be calculated by the program, not assumed to be three. Print every Armstrong number from 1 to 10000 and print the count.

## Understand the idea

An Armstrong number is equal to the sum of each digit raised to the power of the total number of digits.

For example, 153 has three digits:

`1³ + 5³ + 3³ = 1 + 125 + 27 = 153`

The program must also work for numbers with a different number of digits. For 1634, for example, each digit is raised to power 4.

## Logic flow

```mermaid
flowchart TD
    A[Receive n] --> B[Convert n to string]
    B --> C[Find number of digits]
    C --> D[Set total = 0]
    D --> E[For each digit]
    E --> F[Add digit raised to digit-count]
    F --> G{More digits?}
    G -->|Yes| E
    G -->|No| H{total equals n?}
    H -->|Yes| I[Armstrong]
    H -->|No| J[Not Armstrong]
```

## Step-by-step explanation

1. Convert the number to a string so that every digit can be visited separately.
2. `len(digits)` gives the power to use. This is the key requirement: no hard-coded power of 3.
3. Start `total` at zero.
4. Convert each character back to an integer and add `digit ** power`.
5. Compare the sum with the original number.
6. Test all integers from 1 through 10000, inclusive, and collect the matches.

## Expected output

```text
Armstrong numbers from 1 to 10000:
1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407, 1634, 8208, 9474
Total count: 16
```

**Complexity:** For a number with \\(d\\) digits, the function takes \\(O(d)\\) time and \\(O(d)\\) extra space for the string. The range loop checks 10,000 values.

**Common mistakes**
- Always raising digits to power 3. The question explicitly says to calculate the digit count.
- Forgetting that 0! style special cases are irrelevant here: the requested range starts at 1.
- Using `range(1, 10000)`, which excludes 10000. Use `range(1, 10001)`.

---

# Q2 — Palindromic Primes

**Task from the sheet:** Write `is_prime(n)` and `is_palindrome(n)`. Print all numbers below 200 satisfying both conditions, and print the count.

## Understand the two conditions

- **Prime:** an integer greater than 1 with exactly two positive divisors, 1 and itself.
- **Palindrome:** a number that reads the same from left to right and right to left. Examples: 7, 11, 101.

A number must pass **both** tests.

## Logic flow

```mermaid
flowchart TD
    A[Take each n below 200] --> B{Prime?}
    B -->|No| C[Skip n]
    B -->|Yes| D{Palindrome?}
    D -->|No| C
    D -->|Yes| E[Add n to answer list]
    C --> F{More numbers?}
    E --> F
    F -->|Yes| A
    F -->|No| G[Print list and count]
```

## Step-by-step explanation

1. `is_prime` immediately rejects values smaller than 2.
2. It tests possible divisors from 2 while (i 	imes i le n). If a divisor is found, the number is not prime.
3. Checking only up to the square root is sufficient: if \\(n=a\\times b\\), at least one factor cannot be greater than \\(\\sqrt{n}\\).
4. `is_palindrome` converts the number to text and compares it with its reverse, `text[::-1]`.
5. The main loop visits `range(200)`, i.e. 0 through 199, and stores numbers for which both functions return `True`.

## Expected output

```text
Palindromic primes below 200:
2, 3, 5, 7, 11, 101, 131, 151, 181, 191
Total count: 10
```

**Complexity:** The primality test takes \\(O(\\sqrt{n})\\) time; palindrome checking takes \\(O(d)\\), where \\(d\\) is the number of digits.

**Common mistakes**
- Treating 1 as prime. It is not.
- Using `range(1, 200)` and then forgetting that 0 and 1 are not prime anyway; `range(200)` is fine because the function rejects them.
- Checking only prime or only palindrome instead of combining both conditions with `and`.

---

# Q3 — Counting Words

**Task from the sheet:** Use the exact supplied text. Ignore capital letters and punctuation. Use a dictionary to find total and unique words, every word frequency, most frequent word, words appearing exactly twice, and longest word.

## Input text

```python
"The quick brown fox jumps over the lazy dog. The dog barks, the fox runs away! Quick thinking saves the fox."
```

## Logic flow

```mermaid
flowchart TD
    A[Original text] --> B[Convert to lowercase]
    B --> C[Extract alphabetic words]
    C --> D[Build frequency dictionary]
    D --> E[Count total and unique words]
    D --> F[Find maximum frequency]
    D --> G[Select words with frequency 2]
    D --> H[Find maximum word length]
```

## Step-by-step explanation

1. `text.lower()` makes uppercase and lowercase versions equivalent.
2. `re.findall(r"[a-zA-Z]+", ...)` extracts runs of letters. Spaces and punctuation are not counted as words.
3. The dictionary stores a word as the key and its count as the value.
4. For each word, increase its existing count or create it with count 1.
5. `len(words)` is the total number of word occurrences; `len(frequency)` is the number of distinct words.
6. Use the dictionary values to find the highest frequency, then select all keys having that frequency.
7. Select words with count exactly 2.
8. Find the maximum length and collect all words with that length. Collecting a list also handles ties.

## Expected output

```text
Total words: 21
Unique words: 13

Word frequencies:
the: 5
quick: 2
brown: 1
fox: 3
jumps: 1
over: 1
lazy: 1
dog: 2
barks: 1
runs: 1
away: 1
thinking: 1
saves: 1

Most frequent word(s): the
Words appearing exactly twice: quick, dog
Longest word(s): thinking
```

**Complexity:** If there are \\(N\\) words and \\(U\\) unique words, building the dictionary is \\(O(N)\\) expected time. The summary scans the (U) dictionary entries.

**Common mistakes**
- Counting punctuation as part of a word.
- Forgetting to normalize case before counting.
- Confusing total words (21) with unique words (13).
- Printing only one word when multiple words tie for highest frequency or longest length.

---

# Q4 — Linear Equations and NumPy

This question has two parts.

## Q4(a) Solve the system of equations

The supplied equations are:

\\[
x+y+z=6
\\]
\\[
2y+5z=-4
\\]
\\[
2x+5y-z=27
\\]

Write them as (A\mathbf{x}=\mathbf{b}), where:

[
A=\begin{bmatrix}1&1&1\\0&2&5\\2&5&-1\end{bmatrix},
\quad
\mathbf{x}=\begin{bmatrix}x\\y\\z\end{bmatrix},
\quad
\mathbf{b}=\begin{bmatrix}6\\-4\\27\end{bmatrix}
]

### Workflow

```mermaid
flowchart TD
    A[Build A and b] --> B[Calculate determinant]
    B --> C[Calculate rank]
    C --> D{Determinant non-zero?}
    D -->|Yes| E[Compute inverse A]
    E --> F[Calculate inverse A times b]
    F --> G[Verify with np.linalg.solve]
    D -->|No| H[Inverse does not exist]
```

### Step-by-step explanation

1. Put the coefficients of (x,y,z) into the matching columns of the matrix.
2. Put the right-hand-side constants into vector (b).
3. A non-zero determinant means (A) is invertible, so the inverse method can be used.
4. The rank tells the number of linearly independent rows/columns.
5. Compute `np.linalg.inv(A) @ b`.
6. Independently compute `np.linalg.solve(A, b)` and compare using `np.allclose`. Small floating-point differences are normal.

### Expected numerical results

```text
Determinant of A: -21.0
Rank of A: 3

Solution using inverse (x, y, z):
[ 5.  3. -2.]

Solution using np.linalg.solve:
[ 5.  3. -2.]
Both methods agree: True
```

Thus \\(x=5,\\ y=3,\\ z=-2\\).

## Q4(b) Student test scores

Each **row** is one student; each **column** is one test.

\\[
M=\begin{bmatrix}
72&65&80\\
88&92&79\\
55&60&48\\
91&85&94
\\end{bmatrix}
\\]

### Understand NumPy axes

```mermaid
flowchart LR
    A[4 by 3 marks array] --> B[mean axis=1]
    B --> C[One average per row / student]
    A --> D[max axis=0]
    D --> E[One maximum per column / test]
    A --> F[mean of all entries]
    F --> G[Class average]
```

- `axis=1` works across each row, giving four student averages.
- `axis=0` works down each column, giving the highest score in each test.
- `np.mean(marks)` with no axis calculates the average of all 12 marks.

### Expected output

```text
Student averages:
Student 1: 72.33
Student 2: 86.33
Student 3: 54.33
Student 4: 90.00

Highest score in each test:
Test 1: 91
Test 2: 92
Test 3: 94

Class average (all 12 scores): 75.75
Students above class average:
Student 2: 86.33
Student 4: 90.00
```

**Common mistakes**
- Placing the equation coefficients in the wrong matrix row.
- Using `A * b` instead of matrix multiplication `A @ b`.
- Using the wrong axis: `axis=0` for student averages would not produce one value per student.
- Comparing student averages with the average of only one test instead of the class average of all 12 scores.

---

# Q5 — Products Table (SQLite)

**Task from the sheet:** Create `products(id, name, category, price, quantity)`, insert the six supplied rows, update Mouse's price, delete products with zero quantity, write a parameterized category report, and print the two most expensive products.

## SQL workflow

```mermaid
flowchart TD
    A[Create products table] --> B[Insert six rows]
    B --> C[Update Mouse price to 480]
    C --> D[Delete rows with quantity 0]
    D --> E[Run category_report for each category]
    E --> F[Order remaining products by price]
    F --> G[Return top two]
```

## Important SQL concepts

- `CREATE TABLE` defines the table structure.
- `INSERT` adds rows.
- `UPDATE` changes existing rows.
- `DELETE` removes rows matching a condition.
- `SELECT` retrieves data.
- `COUNT(*)` counts matching product rows.
- `SUM(price * quantity)` calculates the total stock value.
- `ORDER BY price DESC LIMIT 2` returns the two highest-priced remaining products.
- The `?` placeholder keeps user-supplied category values separate from SQL text.

## Understanding category_report

The function receives an open database connection and one category name. Its query filters with `WHERE category = ?`. The parameter is passed as a one-element tuple: `(category,)`. The query returns two values: the number of product rows and the sum of price multiplied by quantity. `COALESCE` makes an empty category report return 0 rather than SQL NULL.

## Expected output after the update and deletion

```text
Category reports:
Stationery: 2 product(s), stock value = 4000.00
Electronics: 1 product(s), stock value = 9600.00
Accessories: 2 product(s), stock value = 20500.00

Two most expensive products:
Bag | Accessories | price = 700.00 | quantity = 15
Mouse | Electronics | price = 480.00 | quantity = 20
```

**Why is Keyboard absent?** Its quantity is 0, so part (b) deletes it before the reports and top-two query.

**Why is Mouse 480?** Part (a) updates its original price from 450 to 480 before the stock value is calculated.

**Repeatability note:** This solution drops and recreates only its own `products` practice table on each run, so repeated runs start with the six original rows. The database file is `products_practice.db` in this folder.

**Common mistakes**
- Writing `(category)` instead of `(category,)`; the latter is a one-item tuple in Python.
- Building SQL by concatenating the category into the query instead of using `?`.
- Calculating stock value as `price + quantity` instead of `price * quantity`.
- Forgetting to delete zero-quantity products before printing the two most expensive remaining products.

---

# Q6 — Rainfall Charts (Matplotlib)

**Task from the sheet:** Use the supplied January–December rainfall values. Draw a line chart with markers, a bar chart that highlights months above the yearly average, print the average/wettest/driest months, and display both charts side by side in one figure.

## Data

```python
rain = [12, 18, 35, 80, 150, 290, 340, 310, 220, 90, 30, 15]
```

## Chart workflow

```mermaid
flowchart TD
    A[12 monthly rainfall values] --> B[Calculate yearly average]
    A --> C[Find maximum and minimum]
    B --> D[Assign bar colour based on average]
    A --> E[Draw line chart with markers]
    D --> F[Draw bar chart]
    E --> G[Place both axes side by side]
    F --> G
    G --> H[Add titles and axis labels]
    H --> I[Save figure and display]
```

## Step-by-step explanation

1. The yearly average is `sum(rain) / len(rain)`.
2. `max(rain)` identifies the wettest rainfall value; `rain.index(...)` finds its month position.
3. `min(rain)` and `index` similarly identify the driest month.
4. The line chart uses `marker="o"` so every monthly observation is visible.
5. Each bar is coloured orange if its value is strictly greater than the yearly average; otherwise it is blue.
6. `plt.subplots(1, 2)` creates one row with two chart areas.
7. Titles and axis labels explain what each axis represents. The dashed horizontal line marks the average on the bar chart.
8. The figure is saved as `rainfall_charts.png` in this folder and then displayed.

## Expected printed result

```text
Yearly average rainfall: 132.50 mm
Wettest month: July (340 mm)
Driest month: January (12 mm)
Chart saved as: rainfall_charts.png
```

Months above average: May, June, July, August and September.

## How to read the two charts

- **Line chart:** useful for following the month-to-month trend. The markers identify the exact monthly values.
- **Bar chart:** useful for comparing individual months. The orange bars identify rainfall strictly above 132.5 mm; the blue bars are at or below the average.
- **Side-by-side layout:** both views share the same data, so the trend and month-by-month comparison can be inspected together.

**Common mistakes**
- Using 11 or 13 as the number of months instead of `len(rain)`.
- Confusing the wettest/driest value with its month index.
- Highlighting values equal to the average as above average; the task says **above**, so the condition is `>`.
- Creating two separate figures instead of one figure with two subplots.

---

## Final quick revision

| Question | Remember this |
|---|---|
| Q1 | Armstrong power = number of digits; calculate it dynamically. |
| Q2 | A palindromic prime must satisfy both independent functions. |
| Q3 | Normalize text before counting; dictionary key = word, value = frequency. |
| Q4(a) | (A\mathbf{x}=\mathbf{b}); non-zero determinant permits inverse. |
| Q4(b) | `axis=1` gives row/student averages; `axis=0` gives column/test results. |
| Q5 | Parameterized SQL uses `?`; stock value = price × quantity. |
| Q6 | Average = 132.5 mm; July wettest; January driest; two subplots in one figure. |

## Viva questions

1. What is an Armstrong number? Why must the exponent depend on the digit count?
2. Why is 1 not a prime number?
3. Why is checking divisors only up to the square root sufficient?
4. What is a palindrome? How does Python slice `[::-1]` reverse a string?
5. What is the difference between total words and unique words?
6. Why is a dictionary suitable for frequency counting?
7. What does a regular expression such as `[a-zA-Z]+` match?
8. What are a coefficient matrix and a constant vector?
9. What does a non-zero determinant tell us?
10. What is the difference between `np.linalg.inv(A) @ b` and `np.linalg.solve(A, b)`?
11. What does `np.allclose` check?
12. What do `axis=0` and `axis=1` mean for a 2D NumPy array?
13. What is a primary key in SQLite?
14. Why should SQL values be passed through placeholders?
15. What is the difference between `DELETE` and `DROP TABLE`?
16. What does `ORDER BY price DESC LIMIT 2` do?
17. What is the difference between a line chart and a bar chart?
18. Why are markers useful in a line chart?
19. What is a Matplotlib subplot?
20. Why do we use `tight_layout()`?

## Source and scope

The question statements, supplied equation system, student marks, product rows, text passage and rainfall series are transcribed from **CTP Practice Session, dated 11/11/26 (pages 1–2)**. Explanations and code are written as worked solutions to those exact six questions. No extra question has been added.
