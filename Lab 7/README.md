# Lab 7 — Numerical Calculus and Polynomial Curve Fitting

This teaching group contains Questions 13 and 14 from the compiled experiment sheet.

## Programs

| Question | File | Main concepts |
|---|---|---|
| 13 | `13-numerical-differentiation.py` | Numerical derivative using SciPy |
| 13 | `13-numerical-integration.py` | Definite integration using SciPy quadrature |
| 14 | `14-polynomial-curve-fitting.py` | Second-degree polynomial fitting and plotting |

## Question 14 data

The curve-fitting program uses the six points printed on page 2 of the compiled sheet:

```text
x = [1, 2, 3, 4, 5, 6]
y = [6, 17, 34, 57, 86, 121]
```

They follow the polynomial y = 3x² + 2x + 1.

## Dependencies

```bash
python -m pip install "scipy>=1.15" numpy matplotlib
```

## How to run

```bash
python "Lab 7/13-numerical-differentiation.py"
python "Lab 7/13-numerical-integration.py"
python "Lab 7/14-polynomial-curve-fitting.py"
```

## Concepts to understand

- A derivative describes the instantaneous rate of change of a function.
- A definite integral represents accumulated quantity or signed area over an interval.
- Numerical methods approximate mathematical results using computation.
- A second-degree polynomial has the form y = ax² + bx + c.
- Curve fitting estimates coefficients that make a curve fit the given data.

## Viva preparation

1. Differentiate numerical and symbolic differentiation.
2. What is the meaning of a definite integral?
3. What does the estimated integration error represent?
4. What is curve fitting?
5. What do the coefficients a, b and c represent?
