# Scientific Python Workflows

Hands-on practice in scientific Python, numerical methods, FITS data processing, Git, Bash automation and basic software testing.

## Description

The program integrates sin²(x) over a user-defined interval
using the composite Simpson's rule.

It compares the numerical result with the analytical integral,
reports absolute and relative errors, and saves a plot.

## Requirements

- Python 3 (developed with Python 3.15.3 on macOS)
- NumPy
- SciPy
- Matplotlib
- Astropy
- pytest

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

- `analysis.py`: numerical integration and command-line interface
- `fits_pipeline.py`: synthetic FITS image simulation and background subtraction
- `run_pipeline.sh`: Bash automation of the FITS workflow and tests
- `tests/test_fits_pipeline.py`: automated tests using pytest
- `requirements.txt`: Python dependencies
- `.gitignore`: excluded files and directories
- `README.md`: project documentation

## FITS Pipeline

The project also includes a small pipeline for simulated
astronomical images.

The pipeline generates a Gaussian source with constant
background and Gaussian noise, stores it as FITS data,
estimates the background using sigma-clipped statistics,
and saves a background-subtracted FITS image.

### Run a simulation

```bash
python fits_pipeline.py simulate --size 128 --seed 1 --output results/raw_1.fits
```

### Reduce an image

```bash
python fits_pipeline.py reduce --input results/raw_1.fits --output results/reduced_1.fits
```

### Run the complete workflow

```bash
bash run_pipeline.sh
```

### Run automated tests

```bash
python -m pytest -q
```

### Important note

This is an educational example using synthetic data.
It is not a calibrated astronomical reduction pipeline.
This repository documents guided, hands-on exercises undertaken
to develop familiarity with scientific Python workflows.
It is intended for learning purposes, not production use.
