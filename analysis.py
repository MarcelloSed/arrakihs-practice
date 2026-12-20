
"""Numerical integration of sin^2(x) using Simpson's rule."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import simpson


# --------------------------------------------------
# 1. Scientific functions
# --------------------------------------------------

def integrand(x: np.ndarray) -> np.ndarray:
    """Evaluate sin^2(x) on the grid."""
    return np.sin(x) ** 2


def analytical_integral(xmin: float, xmax: float) -> float:
    """Exact integral of sin^2(x) between two bounds."""
    return (xmax - xmin) / 2 - (
        np.sin(2 * xmax) - np.sin(2 * xmin)
    ) / 4


def numerical_integral(x: np.ndarray, y: np.ndarray) -> float:
    """Integrate sampled values using Simpson's rule."""
    return float(simpson(y, x=x))


# --------------------------------------------------
# 2. Output functions
# --------------------------------------------------

def save_plot(x: np.ndarray, y: np.ndarray, output: Path) -> None:
    """Save the integrand plot to a PNG file."""

    output.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots()
    ax.plot(x, y, label=r"$\sin^2(x)$")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.legend()
    ax.grid(True)

    fig.savefig(output, dpi=150)
    plt.close(fig)


# --------------------------------------------------
# 3. Main program
# --------------------------------------------------

def main() -> None:

    parser = argparse.ArgumentParser(
        description="Numerically integrate sin^2(x) with Simpson's rule."
    )

    parser.add_argument(
        "--xmin", type=float, default=0.0,
        help="Lower integration bound"
    )

    parser.add_argument(
        "--xmax", type=float, default=2 * np.pi,
        help="Upper integration bound"
    )

    parser.add_argument(
        "--n-points", type=int, default=501,
        help="Odd number of grid points (>= 3)"
    )

    parser.add_argument(
        "--output", type=Path, default=Path("signal.png"),
        help="Output plot path"
    )

    args = parser.parse_args()

    # Validate user input
    if not np.isfinite(args.xmin) or not np.isfinite(args.xmax):
        parser.error("Integration bounds must be finite numbers.")

    if args.xmin >= args.xmax:
        parser.error("--xmin must be smaller than --xmax.")

    if args.n_points < 3 or args.n_points % 2 == 0:
        parser.error("--n-points must be an odd integer >= 3.")

    # Construct grid and compute integrals
    x = np.linspace(args.xmin, args.xmax, args.n_points)
    y = integrand(x)

    estimated = numerical_integral(x, y)
    exact = analytical_integral(args.xmin, args.xmax)

    # Compute numerical errors
    absolute_error = abs(estimated - exact)
    relative_error = (
        absolute_error / abs(exact)
        if exact != 0 else float("nan")
    )

    # Print results
    print(f"Number of grid points: {len(x)}")
    print(f"Grid spacing: {x[1] - x[0]:.6f}")
    print(f"Numerical integral: {estimated:.12f}")
    print(f"Analytical result:  {exact:.12f}")
    print(f"Absolute error:     {absolute_error:.6e}")
    print(f"Relative error:     {relative_error:.6e}")

    # Generate plot
    save_plot(x, y, args.output)
    print(f"Figure saved as {args.output}")


if __name__ == "__main__":
    main()













