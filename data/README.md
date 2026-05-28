# Data

This directory contains the de-identified survey data supporting the article.

---

## License

The data in this directory are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

You are free to:
- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:
- **Attribution** — You must give appropriate credit by citing both the article and this dataset (see top-level `CITATION.cff`).

---

## Files

### `processed/tehran_drivers_anonymized.csv`
Original anonymized survey data in Persian (UTF-8).
- **Rows:** 444 platform drivers (primary analytic sample after data cleaning)
- **Columns:** 62 (original survey questions + 11 computed indices)
- **Encoding:** UTF-8 with BOM (Excel-compatible)

### `processed/tehran_drivers_english_coded.csv`
English-coded version of the same data, with both numeric codes and English text labels.
- For each categorical variable, two columns appear side-by-side:
  - `<variable>_code` — numeric code used in analysis
  - `<variable>_label` — English text label
- Computed indices (prefixed `idx_`) are passed through as continuous numerics
- Use this version for analysis if you don't read Persian

### `raw/`
This folder is **empty in the public repository**. The original raw survey export (896 responses) contains data that has not been processed through the privacy protocol and is not redistributed. Researchers who need access to raw data for verification purposes may contact the author directly.

---

## Data dictionary

A complete data dictionary is provided in [`docs/codebook.md`](../docs/codebook.md). It documents every variable, the question it came from, its type, and its coding.

---

## Provenance

| Stage | n | Description |
|---|---|---|
| Raw responses | 896 | Online survey via Porsline platform |
| After spam/duplicate removal | 822 | Removed bot submissions and extreme outliers |
| **Primary analytic sample** | **444** | Plus mild-outlier and logical-consistency rules |
| Strict sample | 206 | Additional attention-check and stricter rules |

The cleaning protocol is fully documented and implemented as code in `code/analysis/`. See also Article Supplementary Material, Table S1.

---

## Ethical considerations

This dataset has been prepared in accordance with research ethics for human-subjects data:

### Anonymization steps applied
1. **Response identifiers removed** — original survey IDs that linked to the survey platform have been stripped
2. **Timestamps removed** — exact response times that could enable timing-based re-identification have been removed
3. **Row order randomized** — original submission order has been replaced with a deterministic shuffle (seed = 1404) to prevent reconstruction
4. **Platform names anonymized** — the two ride-hailing platforms are referred to as "Platform A" and "Platform B" in the English-coded version to avoid potential occupational or legal risk to drivers
5. **No free-text PII** — the survey instrument did not collect names, phone numbers, addresses, vehicle license numbers, or other direct identifiers

### Limitations of anonymization
While the data have been carefully de-identified, users should:
- **Not attempt re-identification** of any respondent
- **Not link** this dataset with external datasets in a way that could reveal individuals
- **Treat aggregated findings** as the unit of analysis, not individual records

### Consent
Participation was voluntary. Respondents were informed at the start of the survey about the academic nature of the research, the anonymous handling of their responses, and the use of findings for the researcher's Master's thesis and academic publications. The data protection protocol committed to anonymization of responses and non-disclosure of platform names — both of which are honoured in this public release.

---

## Reusing this data

If you use this dataset in your own work, please:
1. **Cite both** the article and the dataset (see `CITATION.cff` in the repository root)
2. **Document any modifications** you make to the data
3. **Respect the ethical commitments** described above

For substantive questions about variable construction or interpretation, please consult the codebook first, and the author for anything not covered there.

---

## Known limitations

1. **Cross-sectional design** — the data are a single snapshot; causal inference is not supported
2. **Self-reported perceptions** — variables capture drivers' perceptions, not platform algorithms directly
3. **Convenience sample** — drivers reachable through online channels may differ from the full population
4. **Geographic scope** — Tehran only; not generalisable to other Iranian cities without additional data
5. **Single time period** — collected during late 2025/early 2026; results may not generalise to other periods

These limitations are also discussed in Section 6 of the article.

---

## Contact

For questions about the data:
- **Technical questions** (file format, variable codes): [open a GitHub issue](../../issues)
- **Substantive questions** (research interpretation): contact the author through the corresponding-author channel of the article
