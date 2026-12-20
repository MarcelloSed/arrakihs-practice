
# Scientific Computing Practice

A small Python project for numerical integration and
scientific software development practice.

## Description

The program integrates sin²(x) over a user-defined interval
using the composite Simpson's rule.

It compares the numerical result with the analytical integral,
reports absolute and relative errors, and saves a plot.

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

## Usage

Default execution:

```bash
python analysis.py
```

Custom parameters:

```bash
python analysis.py --n-points 101 --xmin 0 --xmax 3.141592653589793 --output results/test.png
```

Show available options:

```bash
python analysis.py --help
```

## Outputs

The program prints the numerical and analytical integrals,
the grid spacing, and absolute and relative errors.

A PNG plot is saved to the selected output path.

## Project structure

- `analysis.py`: numerical integration and CLI
- `requirements.txt`: Python dependencies
- `.gitignore`: excluded files and directories
- `README.md`: project documentation

