# Lab 7 — Curve Fitting, Differentiation and Integration

This lab applies scientific Python libraries to numerical methods.

## Programs

| File | Question / task | Main concepts |
|---|---|---|
| `curve_fitting.py` | Fit a second-degree polynomial to data and visualize the fit | NumPy polynomial fitting, Matplotlib |
| `diff.py` | Numerically estimate the derivative of a function | Numerical differentiation, SciPy |
| `integral.py` | Numerically integrate a function over an interval | Definite integration, SciPy quadrature |

## Dependencies

```bash
python -m pip install numpy scipy matplotlib
```

## How to run

```bash
python "Lab 7/curve_fitting.py"
python "Lab 7/diff.py"
python "Lab 7/integral.py"
```

## Concepts to understand

- **Curve fitting** finds a mathematical curve that approximates given data points.
- A degree-2 polynomial has the form (y=ax^2+bx+c).
- A derivative describes the instantaneous rate of change of a function.
- A definite integral represents accumulated quantity or signed area over an interval.
- Numerical methods approximate mathematical results using computation.

## Compatibility note

The current `diff.py` imports `scipy.misc.derivative`, an API deprecated in older SciPy releases and removed in newer versions. If it fails with an import error, the code will need an updated numerical-differentiation approach. The original file is retained for now.

## Viva preparation

1. What is curve fitting?
2. What do polynomial coefficients represent?
3. Differentiate numerical and symbolic differentiation.
4. What is the meaning of a definite integral?
5. What is numerical integration error?
