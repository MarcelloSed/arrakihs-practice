#!/usr/bin/env bash

set -euo pipefail

# Run the pipeline for three independent simulations

for seed in 1 2 3
do
    echo "Processing simulation with seed $seed"

    python fits_pipeline.py simulate \
        --size 128 \
        --seed "$seed" \
        --output "results/raw_${seed}.fits"

    python fits_pipeline.py reduce \
        --input "results/raw_${seed}.fits" \
        --output "results/reduced_${seed}.fits"

    echo "Simulation $seed completed."
done

echo "Running automated tests..."
python -m pytest -q

echo "All simulations completed successfully."
