# Lab 7 — Numerical Calculus and Polynomial Curve Fitting

This lab contains Question 13 (numerical differentiation and integration) and Question 14 (polynomial curve fitting).

## Program index

| Question | File | Main concept |
|---|---|---|
| 13(a) | [13-numerical-differentiation.py](13-numerical-differentiation.py) | Numerical derivative with SciPy |
| 13(b) | [13-numerical-integration.py](13-numerical-integration.py) | Definite integral with SciPy |
| 14 | [14-polynomial-curve-fitting.py](14-polynomial-curve-fitting.py) | Quadratic curve fitting and plotting |

## Install dependencies

```bash
python -m pip install "scipy>=1.15" numpy matplotlib
```

Run:

```bash
python "Lab 7/13-numerical-differentiation.py"
python "Lab 7/13-numerical-integration.py"
python "Lab 7/14-polynomial-curve-fitting.py"
```

## Visual learning map

**Q13 — Numerical calculus:** differentiation estimates the slope; integration estimates accumulated area.

```mermaid
flowchart TD
    A[Function f x] --> B[Choose point or interval]
    B --> C[Numerical differentiation]
    C --> D[Approximate slope f prime x]
    B --> E[Numerical integration]
    E --> F[Approximate area under curve]
```

**Q14 — Curve fitting:** observed data points are used to estimate a polynomial that follows their trend.

```mermaid
flowchart LR
    A[Observed x and y data] --> B[Choose polynomial degree]
    B --> C[Fit coefficients]
    C --> D[Calculate predicted y values]
    D --> E[Plot data points and fitted curve]
```


## Visual learning map

**Q13 — Numerical calculus:** differentiation estimates the slope; integration estimates accumulated area.

```mermaid
flowchart TD
    A[Function f x] --> B[Choose point or interval]
    B --> C[Numerical differentiation]
    C --> D[Approximate slope f prime x]
    B --> E[Numerical integration]
    E --> F[Approximate area under curve]
```

**Q14 — Curve fitting:** observed data points are used to estimate a polynomial that follows their trend.

```mermaid
flowchart LR
    A[Observed x and y data] --> B[Choose polynomial degree]
    B --> C[Fit coefficients]
    C --> D[Calculate predicted y values]
    D --> E[Plot data points and fitted curve]
```


## Q13(a) — Numerical differentiation

Differentiation measures the instantaneous rate of change of a function. For:

$$
f(x)=\sin x+\cos x
$$

the exact derivative is:

$$
f'(x)=\cos x-\sin x
$$

The program uses the modern `scipy.differentiate.derivative` API to estimate the derivative at $x=0.5$. It prints SciPy's estimated error and the exact value for comparison.

A simple central-difference idea is:

$$
f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}
$$

A smaller $h$ is not always better: very small steps can increase floating-point round-off error.

## Q13(b) — Numerical integration

The program evaluates:

$$
\int_0^2 (x^3+2x+5)\,dx
$$

SciPy's `quad` returns two values: the estimated integral and an estimate of the absolute numerical error.

The antiderivative is:

$$
\frac{x^4}{4}+x^2+5x
$$

Therefore, the exact value for the given limits is **18**. This gives a useful check against the numerical answer.

## Q14 — Polynomial curve fitting

The model is:

$$
y=ax^2+bx+c
$$

The program uses the six data points:

```text
x = [1, 2, 3, 4, 5, 6]
y = [6, 17, 34, 57, 86, 121]
```

These points lie exactly on $y=3x^2+2x+1$. `curve_fit` estimates the coefficients $a,b,c$. The program then draws the original points and fitted curve, and calculates RMSE (root mean square error):

$$
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}
$$

A value close to zero means the fitted values are close to the supplied data. Real experimental data will generally not fit perfectly.

## Common mistakes

- Confusing a derivative with a definite integral.
- Forgetting that integration limits affect the result.
- Treating the estimated numerical error as the actual error in every case.
- Mixing up $a,b,c$ in the quadratic model.
- Providing fewer than three data points for a quadratic fit.
- Forgetting that Matplotlib may open a separate plot window.

## Complexity

For $n$ data points and a fixed-degree polynomial, fitting is dominated by numerical optimization/linear algebra; plotting the fitted line uses the chosen number of sample points. Numerical differentiation and quadrature function evaluations depend on the adaptive numerical method.

## Viva questions

1. What is numerical differentiation?
2. What is the central difference formula?
3. What happens if the step size is chosen poorly?
4. What is definite integration?
5. What does `quad` return?
6. What is curve fitting?
7. What is the general form of a quadratic polynomial?
8. What is RMSE?
9. What is the difference between interpolation and curve fitting?
10. Why do we plot both the data points and fitted curve?


## Viva answers

1. **What is numerical differentiation?** Estimating a derivative using numerical calculations rather than an algebraic differentiation rule.
2. **What is the central difference formula?** $f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}$.
3. **What if the step size is poorly chosen?** A large step causes truncation error; an extremely small step can amplify round-off error.
4. **What is definite integration?** The signed accumulated area under a function between two limits.
5. **What does `quad` return?** The estimated integral and an estimate of its absolute numerical error.
6. **What is curve fitting?** Finding a mathematical model whose values approximate the supplied observations.
7. **What is a quadratic polynomial?** $y=ax^2+bx+c$.
8. **What is RMSE?** The square root of the mean of squared prediction errors.
9. **Interpolation vs curve fitting?** Interpolation passes through the supplied points; curve fitting generally seeks a best overall fit and need not pass through every point.
10. **Why plot both points and curve?** To visually compare the model with the original observations.
