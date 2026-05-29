# Platform Driver Research — Tehran Ride-Hailing Study

[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](data/README.md)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![Reproducible](https://img.shields.io/badge/results-reproducible-success.svg)](#reproducibility)

> **Replication and supplementary materials for the article:**
> *"Algorithmic management and distributional justice: Evidence from Tehran's platform drivers"*

This repository contains the data, code, and supplementary materials supporting the analysis of algorithmic management in Tehran's ride-hailing platforms. The study uses an online survey of platform drivers (n = 444) to examine how perceived justice, income uncertainty, and work dignity shape drivers' intention to exit the platform.

---

## Quick start

```bash
git clone https://github.com/jalilahmadpour/platform-driver-research.git
cd platform-driver-research
pip install -r code/requirements.txt
python code/analysis/reproduce_main_results.py
```

Expected output: M2 coefficients matching Table 1 of the article (work dignity, income uncertainty, and perceived justice as predictors of definite exit intention).

---

## Repository structure

```
.
├── data/                    # De-identified survey data + codebook
│   ├── processed/           # Anonymized analytic datasets (Persian + English-coded)
│   └── README.md            # Data dictionary, provenance, ethics
│
├── code/                    # All analysis code
│   ├── analysis/            # Main econometric models
│   ├── verification/        # Golden tests, scipy, R cross-check
│   └── requirements.txt
│
├── results/                 # Generated tables and figures
│
├── manuscripts/article1/    # Article, supplementary, title page
│
├── abm/                     # [Placeholder] Agent-based model for Article 2
│
├── docs/                    # Methodology, codebook, validity defense, changelog
│
└── .github/                 # CI/CD workflows and issue templates
```

---

## What's in this repository

### 📊 Data
- **`data/processed/tehran_drivers_anonymized.csv`** — Anonymized survey data (Persian, 444 × 62)
- **`data/processed/tehran_drivers_english_coded.csv`** — English-coded version: each categorical variable has a numeric `_code` column and an English `_label` column side by side
- **`docs/codebook.md`** — Full data dictionary

### 💻 Code
- **Analysis** in Python (statsmodels, scikit-learn); deterministic (seed = 1404)
- **Independent verification** in R, a from-scratch scipy implementation, and sklearn

### 📄 Manuscripts
- **Article 1** (ELRR, Cambridge University Press — Q2 economics)
- **Supplementary material**: cleaning protocol, three-level robustness, diagnostics, computational validity

---

## Key findings

Across data-cleaning thresholds, three perceptual dimensions predict drivers' definite intention to exit:

| Predictor | Direction | Robustness |
|---|---|---|
| **Work dignity** | Higher dignity → lower exit | Significant (p < 0.01) in all three samples |
| **Income uncertainty** | Higher uncertainty → higher exit | Significant in broad and primary samples |
| **Perceived justice** | Higher justice → lower exit | Significant in broad and strict samples; marginal (p = 0.057) in primary |

Primary sample n = 444; results reproduced in Python and R to four-decimal agreement.

---

## Reproducibility

All results in the article can be reproduced from this repository. The pipeline is deterministic (random seed = 1404).

1. **Quick check** (Python):
   ```bash
   python code/analysis/reproduce_main_results.py
   ```
2. **Independent verification** (R 4.3+):
   ```bash
   Rscript code/verification/verify_in_R.R
   ```
   Expected: M1, M2, and M3 coefficients match Python to four decimal places.

A complete record of the data-validation process and a schema-correction changelog is provided in [`docs/schema_fix_changelog.md`](docs/schema_fix_changelog.md).

---

## Ethical considerations

- **Voluntary participation** with informed consent
- **Anonymized data**: no personally identifying information; response IDs, timestamps, and row order removed/randomized
- **Platform anonymity**: the two platforms are labeled "Platform A" and "Platform B" in the English-coded dataset

See [`data/README.md`](data/README.md) for the full data-protection protocol.

---

## Citation

If you use this data or code, please cite both:

**Article:**
> Ahmadpour J, Habibian M and Amadeh H (2026) Algorithmic management and distributional justice: Evidence from Tehran's platform drivers. *The Economic and Labour Relations Review* (under review).

**Repository:**
> Ahmadpour J (2026) Platform Driver Research — Tehran Ride-Hailing Study [Data and code]. https://github.com/jalilahmadpour/platform-driver-research

Machine-readable citation: see [`CITATION.cff`](CITATION.cff)

---

## License

- **Code**: [MIT License](LICENSE)
- **Data and documentation**: [CC BY 4.0](data/README.md)

---

## Roadmap

- [x] **v0.2** — Article 1 replication package (econometric analysis, validated data)
- [ ] **v0.3** — Article 2 replication package (agent-based model)
- [ ] Interactive dashboard for results exploration

---

## Authors

**Jalil Ahmadpour** (lead, corresponding author) · jalil.ahmadpour@gmail.com
**Majid Habibian** (supervisor) · **Hamid Amadeh** (co-supervisor)
Department of Economics, Allameh Tabataba'i University, Tehran

---

## Issues

Found a bug or have a question? Please [open an issue](https://github.com/jalilahmadpour/platform-driver-research/issues).
