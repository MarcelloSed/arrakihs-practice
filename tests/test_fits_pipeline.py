import numpy as np
import pytest
from astropy.io import fits

from fits_pipeline import (
    simulate_image,
    subtract_background,
    write_image,
)


def test_simulation_is_reproducible():
    """The same random seed must reproduce the same image."""

    image1 = simulate_image(64, seed=7)
    image2 = simulate_image(64, seed=7)

    assert np.array_equal(image1, image2)


def test_background_subtraction():
    """The estimated background must be close to the true one."""

    image = simulate_image(128, seed=5)

    reduced, background, noise_std = subtract_background(image)

    assert abs(background - 100.0) < 1.0
    assert abs(np.median(reduced)) < 0.5
    assert noise_std > 0


def test_fits_roundtrip(tmp_path):
    """A written FITS image must be readable without data loss."""

    image = simulate_image(64, seed=3)
    output = tmp_path / "test_image.fits"

    header = fits.Header()
    header["RNGSEED"] = 3

    write_image(output, image, header)

    assert output.exists()

    data = fits.getdata(output)
    saved_header = fits.getheader(output)

    assert np.array_equal(data, image)
    assert saved_header["RNGSEED"] == 3


def test_invalid_image_is_rejected():
    """Background subtraction must reject non-2D input."""

    image = np.ones(10)

    with pytest.raises(ValueError):
        subtract_background(image)

