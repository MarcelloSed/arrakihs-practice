# Scientific Computing Practice

A small scientific computing project developed in Python.

## Description

The program evaluates the definite integral of exp(-x²) between
0 and 2 using Simpson's method and compares the numerical result
with its analytical expression involving the error function.

It also generates a plot of the integrand.

## Requirements

- Python
- NumPy
- SciPy
- Matplotlib

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Execution

Run:

```bash
python analysis.py
```

## Output

The program prints the numerical integral, its reference value,
and the absolute error. It also saves a plot as gaussian.png.
