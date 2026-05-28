# Platform Driver Research — Tehran Ride-Hailing Study

[![DOI](https://zenodo.org/badge/DOI/PLACEHOLDER.svg)](https://doi.org/PLACEHOLDER)
[![License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![License: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](data/README.md)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)

> **Replication and supplementary materials for the article:**
> *"Algorithmic management and distributional justice: Evidence from Tehran's platform drivers"*

This repository contains the data, code, and supplementary materials supporting the analysis of algorithmic management in Tehran's ride-hailing platforms. The study uses an online survey of platform drivers (n = 444) to examine how perceived justice, income uncertainty, and work dignity shape drivers' intention to exit the platform.

---

## Quick start

```bash
# Clone the repository
git clone https://github.com/jalilahmadpour/platform-driver-research.git
cd platform-driver-research

# Install dependencies
pip install -r code/requirements.txt

# Reproduce the main results
python code/analysis/reproduce_main_results.py
```

Expected output: M2 coefficients matching Table 1 of the article (4-decimal precision).

---

## Repository structure

```
.
├── data/                    # De-identified survey data + codebook
│   ├── processed/           # Anonymized analytic datasets
│   └── README.md            # Data dictionary, provenance, ethics
│
├── code/                    # All analysis code
│   ├── analysis/            # Main econometric models
│   ├── verification/        # Golden tests, scipy, R cross-check
│   └── notebooks/           # Jupyter notebooks for exploration
│
├── results/                 # Generated tables, figures, supplementary
│
├── manuscripts/             # Article drafts and supplementary material
│   └── article1/            # Article 1: ELRR submission
│
├── abm/                     # [Placeholder] Agent-based model for Article 2
│
├── docs/                    # Methodology, codebook, validity defense
│
└── .github/                 # CI/CD workflows and issue templates
```

---

## What's in this repository

### 📊 Data
- **`data/processed/tehran_drivers_anonymized.csv`** — Original anonymized survey data (Persian)
- **`data/processed/tehran_drivers_english_coded.csv`** — English-coded version with numeric codes and English labels side-by-side
- **`docs/codebook.md`** — Full data dictionary in English

### 💻 Code
- **Analysis pipeline** in Python (statsmodels, scikit-learn)
- **Independent verification** in R, scipy from-scratch, and sklearn
- **Reproducible**: random seed = 1404, deterministic outputs

### 📄 Manuscripts
- **Article 1** (Q2 economics journal): "Algorithmic management and distributional justice"
- **Supplementary material**: cleaning protocol, robustness, diagnostics, computational validity

### 🔬 Verification artifacts
- Three independent statistical environments confirm the main results
- Golden tests with synthetic data of known coefficients
- See [`docs/validity_defense.md`](docs/validity_defense.md)

---

## Reproducibility

All results in the article can be reproduced from this repository. The analysis pipeline is deterministic (fixed random seed = 1404). To verify:

1. **Quick check** (Python only):
   ```bash
   python code/analysis/reproduce_main_results.py
   ```

2. **Independent verification** (R, requires R 4.3+):
   ```bash
   Rscript code/verification/verify_in_R.R
   ```
   Expected: M2 coefficients agree with Python to 4 decimal places.

3. **Full verification suite** (golden tests + triangulation):
   ```bash
   python code/verification/run_all_checks.py
   ```

---

## Ethical considerations

This study was conducted with attention to participant welfare:

- **Voluntary participation** with informed consent
- **Anonymized data**: no personally identifying information; response IDs, timestamps, and row order have been removed/randomized
- **Platform anonymity**: the two ride-hailing platforms are labeled as "Platform A" and "Platform B" in the public dataset to avoid occupational or legal risk to drivers
- **No harm**: no information is included that could endanger respondents

See [`data/README.md`](data/README.md) for full data-protection protocol.

---

## Citation

If you use this data or code, please cite both:

**Article:**
> Ahmadpour, J. (forthcoming). Algorithmic management and distributional justice: Evidence from Tehran's platform drivers. *The Economic and Labour Relations Review*.

**Dataset:**
> Ahmadpour, J. (2026). Tehran ride-hailing driver survey [Data set]. Zenodo. https://doi.org/PLACEHOLDER

Machine-readable citation: see [`CITATION.cff`](CITATION.cff)

---

## License

- **Code**: [MIT License](LICENSE) — free to use, modify, and distribute with attribution
- **Data and documentation**: [CC BY 4.0](data/README.md) — free to use with attribution

---

## Roadmap

- [x] **v0.1** — Article 1 replication package (econometric analysis)
- [ ] **v0.2** — Article 2 replication package (Agent-Based Model)
- [ ] **v0.3** — Interactive dashboard for results exploration

---

## Author

**Jalil Ahmadpour**
Master's in Islamic Economics
Allameh Tabataba'i University, Tehran
Supervisors: Dr. Habibian (advisor), Dr. Amadeh (co-advisor)

---

## Acknowledgements

This research was conducted as part of a Master's thesis at Allameh Tabataba'i University. The author thanks the 896 platform drivers who participated in the survey, and the supervisors for guidance throughout the project.

---

## Issues and contributions

Found a bug or have a question? Please [open an issue](https://github.com/jalilahmadpour/platform-driver-research/issues).

For substantive academic correspondence about the research, please contact the author directly.
