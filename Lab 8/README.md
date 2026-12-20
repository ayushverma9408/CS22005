# Lab 8 — Numerical Minimization

This lab contains Question 15.

## Program

| Question | File | Main concepts |
|---|---|---|
| 15 | [15-numerical-minimization.py](15-numerical-minimization.py) | Objective function, initial guess, numerical optimization |

## Install and run

```bash
python -m pip install scipy
python "Lab 8/15-numerical-minimization.py"
```

## Visual learning map

The objective function forms a bowl-shaped surface. The optimizer searches for the lowest point, starting from an initial guess.

```mermaid
flowchart TD
    A[Define objective function] --> B[Choose initial guess]
    B --> C[Optimizer evaluates nearby candidates]
    C --> D{Converged successfully?}
    D -->|No| E[Continue or inspect failure]
    E --> C
    D -->|Yes| F[Read minimum point and function value]
    F --> G[Check result and interpretation]
```


## Understand the function

The program minimizes:

$$
f(x,y)=(x-2)^2+(y-2)^2
$$

Each squared term is non-negative. Both become zero at $x=2$ and $y=2$. Therefore:

$$
f(2,2)=0
$$

This is the global minimum for this particular function.

## How the code works

1. The function `f(v)` receives the variables together in a list/array-like object.
2. It unpacks the two values into `x` and `y`.
3. `initial_guess = [0, 0]` tells the optimizer where to begin searching.
4. `minimize(f, initial_guess)` runs SciPy's numerical optimization routine.
5. The result contains the point found (`result.x`), function value (`result.fun`), success flag and a status message.

Always inspect `result.success` and `result.message`; do not assume every optimization run has converged.

## Important concepts

- **Objective function:** quantity to minimize or maximize.
- **Initial guess:** starting point for an iterative method.
- **Local minimum:** no nearby point has a smaller function value.
- **Global minimum:** smallest value over the entire allowed domain.
- **Constraint:** restriction on the values variables may take.

An optimizer can find a local minimum rather than a global one for complicated functions. The present function is a simple convex quadratic, so its global minimum at $(2,2)$ is easy to verify mathematically.

## Common mistakes

- Passing separate variables when the optimizer expects one vector argument.
- Printing the result without checking whether optimization succeeded.
- Assuming every function has only one minimum.
- Forgetting to define bounds or constraints when the question requires them.

## Viva questions

1. What is optimization?
2. What is an objective function?
3. Why is an initial guess needed?
4. Differentiate local and global minima.
5. What does `result.x` contain?
6. What does `result.fun` contain?
7. Why should `result.success` be checked?
8. Why is the minimum of this function zero?


## Viva answers

1. **What is optimization?** The process of finding variable values that minimize or maximize an objective.
2. **What is an objective function?** The mathematical function whose value is being optimized.
3. **Why is an initial guess needed?** Many numerical optimizers use it as the starting point for their search.
4. **Local vs global minimum?** A local minimum is smallest in a nearby region; a global minimum is smallest over the entire allowed domain.
5. **What does `result.x` contain?** The variable values found by the optimizer.
6. **What does `result.fun` contain?** The objective-function value at the returned point.
7. **Why check `result.success`?** It indicates whether the optimizer reports successful termination.
8. **Why is this function's minimum zero?** Both squared terms are non-negative and become zero together at $(2,2)$.
