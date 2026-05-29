# Data

De-identified survey data supporting the article.

## License
Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite both the article and this dataset (see `CITATION.cff`).

## Files
- **`processed/tehran_drivers_anonymized.csv`** — Anonymized survey data in Persian (444 rows × 62 columns, UTF-8 with BOM)
- **`processed/tehran_drivers_english_coded.csv`** — English-coded version. Each categorical variable appears as two columns: `<var>_code` (numeric) and `<var>_label` (English text). Computed indices (`idx_`) are continuous numerics.
- **`raw/`** — Empty in the public repo. Raw survey export (896 responses) is not redistributed.

A full data dictionary is in [`docs/codebook.md`](../docs/codebook.md).

## Provenance
| Stage | n | Description |
|---|---|---|
| Raw responses | 896 | Online survey |
| After spam/outlier removal | 822 | Broad usable sample |
| **Primary analytic sample** | **444** | + logical-consistency rules |
| Strict sample | 225 | + stricter rules |

## Ethics
1. Response identifiers removed
2. Exact timestamps removed
3. Row order randomized (seed = 1404)
4. Platform names anonymized (Platform A / B)
5. No free-text PII collected

Participation was voluntary and anonymous. Do not attempt re-identification.

## Limitations
Cross-sectional; self-reported perceptions; convenience sample reachable online; Tehran only; collected late 2025/early 2026.
