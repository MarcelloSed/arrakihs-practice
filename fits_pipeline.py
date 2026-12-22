
"""A small pipeline for simulated astronomical FITS images."""

import argparse
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.stats import sigma_clipped_stats


# --------------------------------------------------
# 1. Simulate an astronomical image
# --------------------------------------------------

def simulate_image(size: int, seed: int) -> np.ndarray:
    """Create a Gaussian source with background and noise."""

    if size < 32 or seed < 0:
        raise ValueError("Size must be >= 32 and seed >= 0.")

    rng = np.random.default_rng(seed)

    yy, xx = np.indices((size, size))
    center = (size - 1) / 2
    width = size / 20

    source = 200.0 * np.exp(
        -((xx - center) ** 2 + (yy - center) ** 2)
        / (2 * width ** 2)
    )

    background = 100.0
    noise = rng.normal(0.0, 2.0, size=(size, size))

    return (source + background + noise).astype(np.float32)


# --------------------------------------------------
# 2. Background subtraction
# --------------------------------------------------

def subtract_background(image: np.ndarray):
    """Estimate and subtract a constant image background."""

    if image.ndim != 2 or not np.isfinite(image).all():
        raise ValueError("Expected a finite 2D image.")

    _, background, noise_std = sigma_clipped_stats(
        image, sigma=3.0, maxiters=5
    )

    reduced = image.astype(np.float64) - float(background)

    return (
        reduced.astype(np.float32),
        float(background),
        float(noise_std),
    )


# --------------------------------------------------
# 3. FITS output
# --------------------------------------------------

def write_image(path: Path, image: np.ndarray,
                header: fits.Header) -> None:
    """Write an image and its metadata to a FITS file."""

    path.parent.mkdir(parents=True, exist_ok=True)

    fits.PrimaryHDU(
        data=image.astype(np.float32),
        header=header,
    ).writeto(path, overwrite=True)


# --------------------------------------------------
# 4. Command-line interface
# --------------------------------------------------

def main() -> None:

    parser = argparse.ArgumentParser(
        description="Simulate and reduce astronomical FITS images."
    )

    commands = parser.add_subparsers(
        dest="command", required=True
    )

    simulate = commands.add_parser(
        "simulate", help="Generate a synthetic FITS image."
    )
    simulate.add_argument("--size", type=int, default=128)
    simulate.add_argument("--seed", type=int, default=1)
    simulate.add_argument("--output", type=Path, required=True)

    reduce = commands.add_parser(
        "reduce", help="Subtract the image background."
    )
    reduce.add_argument("--input", type=Path, required=True)
    reduce.add_argument("--output", type=Path, required=True)

    args = parser.parse_args()

    if args.command == "simulate":

        if args.size < 32 or args.seed < 0:
            parser.error("--size must be >= 32 and --seed >= 0.")

        image = simulate_image(args.size, args.seed)

        header = fits.Header()
        header["PROCSTEP"] = "SIMULATE"
        header["RNGSEED"] = args.seed
        header["BKGLEVEL"] = 100.0
        header["BUNIT"] = "count"
        header.add_history("Synthetic Gaussian source with noise.")

        write_image(args.output, image, header)

        print(f"Simulated image saved: {args.output}")
        print(f"Shape: {image.shape}")

    elif args.command == "reduce":

        # Prevent accidental overwriting of the input FITS file
        if args.input.resolve() == args.output.resolve():
            parser.error("Input and output paths must be different.")

        if not args.input.is_file():
            parser.error(f"Input file not found: {args.input}"
    )
        with fits.open(args.input) as hdul:

            if hdul[0].data is None:
                parser.error("Primary HDU has no image data.")

            image = np.array(hdul[0].data, dtype=np.float64)
            header = hdul[0].header.copy()

        reduced, background, noise_std = subtract_background(
            image
        )

        header["PROCSTEP"] = "BKG_SUB"
        header["BKGEST"] = (background, "Estimated background")
        header["BKGSTD"] = (noise_std, "Clipped noise std")
        header["SRCFILE"] = args.input.name
        header.add_history("Constant background subtracted.")

        write_image(args.output, reduced, header)

        print(f"Estimated background: {background:.4f}")
        print(f"Estimated noise std:  {noise_std:.4f}")
        print(f"Reduced image saved:  {args.output}")


if __name__ == "__main__":
    main()

