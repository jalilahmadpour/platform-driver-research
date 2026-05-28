# Code

This directory contains all analysis and verification code.

## Structure

```
code/
├── analysis/        # Main econometric analysis
├── verification/    # Independent verification (R, scipy, sklearn)
├── notebooks/       # Jupyter notebooks for interactive exploration
├── requirements.txt # Python dependencies
└── README.md        # This file
```

## Quick start

```bash
# From repository root
pip install -r code/requirements.txt
python code/analysis/reproduce_main_results.py
```

## Reproducibility guarantees

- **Deterministic**: random seed = 1404 in all scripts
- **Pinned dependencies**: see `requirements.txt`
- **Tested on**: Python 3.10, 3.11, 3.12 (see `.github/workflows/reproducibility.yml`)
- **Independently verified**: see `verification/` and `docs/validity_defense.md`

## Files

### `analysis/`
- `reproduce_main_results.py` — Standalone script that reproduces Table 1 of Article 1 from the public CSV

### `verification/`
- `verify_in_R.R` — Independent reproduction in R (requires R 4.3+, MASS package)
- `golden_tests.py` — Synthetic-data tests with known coefficients
- `scipy_verifier.py` — From-scratch implementation of binary logit using `scipy.optimize`
- `runner.py` — Orchestrates the full verification suite
- `validity_doc.py` — Generates the validity defense document

### `notebooks/`
Currently empty. Will contain Jupyter notebooks for exploratory analysis if added.

## Conventions

- Code style: PEP 8, formatted with `black`
- Linting: `ruff`
- Tests: `pytest`
- Persian comments are intentional in some files for the author's reference; English docstrings and variable names are used throughout.
