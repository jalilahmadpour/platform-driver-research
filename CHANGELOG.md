# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0] — 2026-05-28

### Initial release

First public release accompanying the submission of Article 1 to *The Economic and Labour Relations Review*.

**Included:**
- Anonymized survey dataset (n = 444), Persian original + English-coded version
- Full data dictionary (codebook)
- Analysis pipeline (Python) reproducing all main and supplementary results
- Independent verification scripts (R, scipy from-scratch, sklearn)
- Article 1 manuscript draft and supplementary material
- Methodology documentation
- Validity defense document

**Verification status:**
- All 422 unit tests pass
- M2 coefficients reproduced to 4-decimal agreement across Python (statsmodels), R (`glm`), scipy from-scratch, and sklearn
- Golden tests with synthetic data: PASS

**Notes:**
- ABM module (`abm/`) is a placeholder for Article 2 and is currently empty.
- DOI placeholders to be replaced upon Zenodo deposit.

---

## Upcoming

### [0.2.0] — Planned

- Add agent-based model code (Article 2)
- Add policy simulation outputs
- Add interactive dashboard for results

### [0.3.0] — Planned

- Persian translation of Article 1
- Extended robustness checks
- Additional cross-platform comparisons
