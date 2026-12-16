# Lab 1 — Python Fundamentals

This lab introduces user-defined functions, recursion, conditionals and loops through number problems and sequences.

## Programs

| File | Question / task | Main concepts |
|---|---|---|
| `1-prime-factorial.py` | Calculate a number's factorial and test whether it is prime | Functions, recursion, loops, conditionals |
| `2-fibonacci.py` | Generate the Fibonacci series using a recursive function | Recursion, base cases, loops |

## How to run

Run commands from the repository root:

```bash
python "Lab 1/1-prime-factorial.py"
python "Lab 1/2-fibonacci.py"
```

## Concepts to understand

- **Factorial:** (n! = n \times (n-1) \times \cdots \times 1), with (0! = 1).
- **Prime test:** a prime number is an integer greater than 1 with no positive divisors other than 1 and itself.
- **Recursion:** a function calls itself; every recursive solution needs a base case.
- **Fibonacci:** each term after the first two is the sum of the previous two terms.

## Complexity notes

- The prime test checks divisors only up to √n, so it takes (O(\sqrt n)) time.
- The recursive Fibonacci implementation recomputes many values. Its running time is exponential, approximately (O(2^n)), with recursion depth (O(n)).

## Important edge cases

- Factorial is defined for non-negative integers; the current program does not validate negative input.
- 0 and 1 are not prime.
- Fibonacci input should be a non-negative number of terms.
- The recursive Fibonacci implementation is suitable for small inputs, not large sequences.

## Viva preparation

1. What is the base case in the factorial function?
2. Why is 1 not a prime number?
3. Why does checking divisors only up to the square root work?
4. What is recursion? What happens if a base case is missing?
5. Why is the recursive Fibonacci implementation inefficient for large (n)?
