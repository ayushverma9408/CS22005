# Lab 8 — Numerical Minimization

This teaching group contains Question 15 from the compiled experiment sheet.

## Program

| Question | File | Main concepts |
|---|---|---|
| 15 | `15-numerical-minimization.py` | Objective functions, optimization, numerical minimization |

The program minimizes:

```text
f(x, y) = (x - 2)^2 + (y - 2)^2
```

The theoretical minimum is 0 at (2, 2).

## Dependency

```bash
python -m pip install scipy
```

## How to run

```bash
python "Lab 8/15-numerical-minimization.py"
```

## Concepts to understand

- An **objective function** is the function an optimization algorithm tries to minimize or maximize.
- An **initial guess** is the starting point for an iterative numerical method.
- An optimizer returns an estimated solution and information about the optimization process.
- Numerical optimization can depend on the initial guess and the shape of the function.

## Viva preparation

1. What is optimization?
2. What is an objective function?
3. Why does the minimization routine need an initial guess?
4. What is the difference between a local and global minimum?
5. How can you verify the result for this particular quadratic function?
