# Lab 1 — Python Fundamentals (Q1–Q2)

This guide assumes you are starting from **zero Python knowledge**. Read the explanation, trace the example by hand, run the program, and then try changing the input.

## What you will learn

- How Python runs instructions from top to bottom.
- Variables, numbers, input and output.
- Functions: reusable named blocks of code.
- Conditions (if/else) and loops (for/while).
- Recursion: a function calling itself.
- How to test boundary cases and understand time complexity.

## Visual learning map

These diagrams show the two main algorithms before you read the code.

**Q1 — Factorial and prime test**

```mermaid
flowchart TD
    A[Read integer n] --> B[Calculate factorial]
    B --> C{Is n less than 2?}
    C -->|Yes| H[Not prime]
    C -->|No| D[Start divisor i = 2]
    D --> E{i squared <= n?}
    E -->|No| G[No divisor found: prime]
    E -->|Yes| I{n mod i equals 0?}
    I -->|Yes| H
    I -->|No| J[Increase i]
    J --> E
```

**Q2 — Fibonacci recursion**

```mermaid
flowchart TD
    A[fib n] --> B{n is 0 or 1?}
    B -->|Yes| C[Return n]
    B -->|No| D[Return fib n-1 plus fib n-2]
    D --> E[Combine the two smaller answers]
```


---

## Q1 — Factorial and prime-number test

**Problem in simple words:** Read one whole number. Find its factorial and tell whether it is prime.

### 1. Understand the two ideas

**Factorial** means multiplying all whole numbers from 1 up to the given number.

Example: 5! = 5 × 4 × 3 × 2 × 1 = 120.

By definition, 0! = 1. This program accepts only non-negative integers.

**Prime number** means an integer greater than 1 that has exactly two positive factors: 1 and itself.

- 2 is prime: its only positive factors are 1 and 2.
- 7 is prime.
- 9 is not prime because 9 is divisible by 3.
- 0 and 1 are not prime.

### 2. Python building blocks

| Syntax | Meaning |
|---|---|
| def factorial(n): | Define a function named factorial; n is its input. |
| return result | Send a calculated value back to the caller. |
| range(1, n + 1) | Generate 1 through n; the ending value is excluded. |
| result *= i | Short form of result = result * i. |
| n % i | Remainder after dividing n by i. A zero remainder means i divides n exactly. |
| i * i <= n | Check possible factors up to the square root without floating-point square roots. |
| try/except | Handle invalid input instead of crashing. |

### 3. Logic, step by step

**Factorial function**

1. Start with result = 1.
2. Visit each integer from 1 to n.
3. Multiply the current result by that integer.
4. Return the final result.

Dry run for n = 4:

| i | Calculation | result |
|---:|---|---:|
| Start | — | 1 |
| 1 | 1 × 1 | 1 |
| 2 | 1 × 2 | 2 |
| 3 | 2 × 3 | 6 |
| 4 | 6 × 4 | 24 |

**Prime function**

1. If n is 0, 1 or negative, return False.
2. Start checking possible divisors from 2.
3. If any divisor leaves remainder 0, n is not prime.
4. If no divisor is found up to the square root, n is prime.

Dry run for n = 11: check 2 (remainder 1), 3 (remainder 2). The next check would have 4 × 4 > 11, so stop. No divisor was found; 11 is prime.

### 4. Sample run

Input:
~~~text
Enter a non-negative integer: 5
~~~

Output:
~~~text
The factorial of 5 is: 120
5 is a prime number.
~~~

Input 4 gives factorial 24 and says 4 is not prime.

### 5. Complexity

Let n be the input number.

- Factorial: **O(n)** time, **O(1)** extra space.
- Prime check: **O(√n)** time, **O(1)** extra space.

### 6. Common mistakes

- Starting the prime test at 1: every integer is divisible by 1, so that test proves nothing.
- Calling 1 prime: a prime number must be greater than 1.
- Writing range(1, n) for factorial: this stops at n−1; use n + 1.
- Starting factorial result at 0: multiplying anything by 0 always gives 0.
- Forgetting invalid input handling: int("hello") raises ValueError.

---

## Q2 — Fibonacci series using recursion

**Problem in simple words:** Ask how many terms are needed, then print that many Fibonacci numbers.

### 1. Understand the sequence

The sequence begins:

**0, 1, 1, 2, 3, 5, 8, 13, 21, ...**

After the first two terms, each new term is the sum of the previous two:

**fib(n) = fib(n − 1) + fib(n − 2)**

The position starts at zero:

| Position n | fib(n) |
|---:|---:|
| 0 | 0 |
| 1 | 1 |
| 2 | 1 |
| 3 | 2 |
| 4 | 3 |
| 5 | 5 |

### 2. What is recursion?

Recursion happens when a function calls itself to solve a smaller version of the same problem.

Every recursive solution needs:
- **Base case:** the simple case whose answer is already known.
- **Recursive case:** reduce the problem and call the function again.

In this program, fib(0) returns 0 and fib(1) returns 1. Any larger position uses the two previous positions.

Without base cases, calls would continue until Python raises a recursion-depth error.

### 3. Why is lru_cache used?

A plain recursive Fibonacci function calculates the same positions repeatedly. For example, both fib(4) and fib(5) need fib(3).

The @lru_cache decorator remembers answers already calculated. This technique is called **memoization**. It keeps the recursive approach while avoiding repeated work.

### 4. Dry run

To calculate fib(4):

- fib(4) = fib(3) + fib(2)
- fib(3) = fib(2) + fib(1)
- fib(2) = fib(1) + fib(0) = 1
- fib(1) = 1, and fib(0) = 0
- Therefore fib(3) = 1 + 1 = 2
- Therefore fib(4) = 2 + 1 = 3

### 5. Sample run

Input:
~~~text
Enter the number of terms: 7
~~~

Output:
~~~text
Fibonacci series:
0 1 1 2 3 5 8
~~~

If the input is 0, the program prints an empty series line. Negative term counts are rejected.

### 6. Complexity

With memoization, generating n terms takes **O(n)** time and **O(n)** cache/recursion space. Without memoization, the simple recursive version takes exponential time because it repeats work.

---

## Viva preparation — with answers

1. **What is a function?** A named, reusable block of code that performs a task.
2. **What is a parameter?** A variable listed in a function definition that receives an input value.
3. **What does return do?** It sends a result back and ends that function call.
4. **What is factorial of zero?** 1, by mathematical definition.
5. **Why is 1 not prime?** It has only one positive factor, but a prime must have exactly two.
6. **What does % do?** It returns the remainder after division.
7. **Why check divisors only up to √n?** Any factor larger than √n must pair with a factor smaller than √n.
8. **What is recursion?** A function solving a problem by calling itself on smaller inputs.
9. **What is a base case?** A condition that stops recursion and returns a known answer.
10. **What is memoization?** Saving previous function results so they do not need to be calculated again.
11. **Difference between for and while?** A for loop commonly visits a sequence; a while loop repeats while a condition remains true.
12. **What is the time complexity of the prime check?** O(√n).

## How to run

Run these commands from the repository root:

~~~bash
python "Lab 1/1-prime-factorial.py"
python "Lab 1/2-fibonacci.py"
~~~

Both programs use only the Python standard library.
