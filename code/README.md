# Code

## Quick start
```bash
pip install -r code/requirements.txt
python code/analysis/reproduce_main_results.py
```

## Reproducibility
- Deterministic: random seed = 1404
- Tested on Python 3.10–3.12
- Independently verified in R, scipy (from scratch), and sklearn

## Files
- `analysis/reproduce_main_results.py` — reproduces Table 1 (M2) from the public CSV
- `verification/verify_in_R.R` — independent reproduction in R (needs R 4.3+, MASS)
- `verification/golden_tests.py`, `scipy_verifier.py`, `runner.py` — verification suite
