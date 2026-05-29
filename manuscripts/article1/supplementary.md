# Supplementary material

## Algorithmic management and distributional justice: Evidence from Tehran's platform drivers

*This supplementary material accompanies the main article and is not counted toward the 8,000-word limit. It documents the data-cleaning protocol, the robustness of the main results across cleaning thresholds, the model diagnostics, and the computational-validity checks. Tables are numbered S1–S5.*

---

## A. Survey instrument and sample construction

The data were collected through an online survey instrument administered to ride-hailing drivers operating in Tehran. Participation was voluntary and responses were anonymous; in line with the study's data-protection protocol, no personally identifying information (name, contact number, or response-level identifier) is retained in the analytic or the publicly archived dataset, and platform names are handled so as to avoid any occupational or legal harm to respondents.

The instrument elicited (i) demographic and work-pattern information (age band, experience band, platform(s) used, full-time versus supplementary status, income band); (ii) perceptual items underlying the constructs of perceived justice, income uncertainty (gharar), work dignity, perceived transparency, and the expectation gap; and (iii) items used to construct the distributional indices.

## B. Data-cleaning protocol

A pre-specified, multi-stage cleaning protocol was applied to the 896 raw responses. The protocol comprises five rule groups (spam/duplicate removal; completeness; outlier detection; logical-consistency checks; and attention checks) and is implemented at three levels of stringency. Reporting results at all three levels allows readers to assess whether findings depend on particular cleaning choices.

**Table S1.** Sample construction across cleaning levels

| Stage | Description | n | Removed |
|---|---|---|---|
| Raw responses | All submissions | 896 | — |
| Broad usable | After spam/duplicate and extreme-outlier removal | 822 | 74 |
| Primary (clean) | + mild-outlier and logical-consistency rules | 444 | 378 |
| Strict | + attention-check and stricter consistency rules | 225 | 219 |

*Note: All three models (binary and ordered logit) use n = 444 on the primary sample with complete cases on all covariates. The largest single source of exclusion at the primary level was logical inconsistency between reported average and maximum income.*

## C. Descriptive distributional indices

**Table S2.** Distributional indices (primary sample)

| Index | Construct | Interpretation |
|---|---|---|
| CV (income) | Coefficient of variation of income | Higher = greater income variability |
| Driver fare share | Perceived share of fare retained | Lower = larger platform commission |
| Perceived transparency (α) | Clarity of pricing/allocation | Lower = more opaque algorithmic management |
| Perceived risk–reward (PRR) | Proportionality of risk to reward | Lower = less proportionate |

*Note: Indices are reported here to document the descriptive layer of the analysis envisaged at the design stage; full distributions are available in the archived materials.*

## D. Robustness across cleaning levels

The three perceptual predictors of the main binary logistic model (Table 1 in the article) retain their expected signs across all three cleaning levels. Table S3 reports the coefficient on each at each level.

**Table S3.** Robustness of the main coefficients across cleaning levels

| Construct | Broad (n = 822) | Primary (n = 444) | Strict (n = 225) |
|---|---|---|---|
| Perceived justice | −0.366 *** | −0.230 † | −0.362 * |
| Income uncertainty | +0.229 * | +0.268 * | +0.198 |
| Work dignity | −0.478 *** | −0.626 *** | −0.644 ** |
| Pseudo-R² | 0.087 | 0.090 | ~0.12 |

*Note: † p < 0.10, \* p < 0.05, ** p < 0.01, *** p < 0.001. Work dignity is significant at p < 0.01 in all three samples and is the most consistent predictor. Perceived justice is significant in the broad (p < 0.001) and strict (p = 0.048) samples and marginally significant in the primary sample (p = 0.057). Income uncertainty is significant in the broad and primary samples and retains its positive sign in the strict sample, where reduced power at n = 225 widens the confidence interval. All three predictors retain their expected sign across every specification.*

## E. Model diagnostics

A standard battery of diagnostics was applied to the three models (one binary, two ordered logistic). All passed the conventional thresholds.

**Table S4.** Model diagnostics (primary sample)

| Test | Model | Statistic | Result |
|---|---|---|---|
| Brant parallel-lines (overall) | Perceived justice (ordered) | χ² = 4.61, p = 0.798 | Proportional-odds assumption holds |
| Brant parallel-lines (overall) | Dissatisfaction (ordered) | χ² = 5.82, p = 0.667 | Proportional-odds assumption holds |
| Hosmer–Lemeshow | Exit intention (binary) | χ² = 2.34, p = 0.969 | Good fit |
| Maximum VIF | Exit intention (binary) | 2.1 | Below threshold of 5 |
| Discrimination (AUC) | Exit intention (binary) | 0.69 | Acceptable |

*Note: Collinearity is not a concern (all VIFs well below 5). The proportional-odds assumption is satisfied for both ordered models. The binary model shows good calibration (Hosmer–Lemeshow) and acceptable discrimination (AUC).*

## F. Computational validity

To guard against computational error, the principal model was estimated and cross-checked in more than one statistical environment. The coefficients reported in Table 1 of the article were reproduced independently using a second statistical language, with agreement to four decimal places on every coefficient. The estimation was further checked against an independent implementation of the logistic likelihood and against a separate machine-learning library; the maximum discrepancy in any coefficient across implementations was below 0.002. Synthetic-data recovery checks, in which data were generated from known coefficients and the estimator was confirmed to recover them within tolerance, were also performed. The analysis code required to reproduce all results is archived in the public repository accompanying this article.

**Table S5.** Cross-environment reproduction of the main model (selected coefficients)

| Construct | Environment 1 (Python) | Environment 2 (R) | Difference |
|---|---|---|---|
| Perceived justice | −0.2300 | −0.2300 | 0.0000 |
| Income uncertainty | +0.2677 | +0.2677 | 0.0000 |
| Work dignity | −0.6262 | −0.6262 | 0.0000 |

*Note: Differences are at or below the four-decimal display precision. Coefficients reproduced in R 4.3.3 (`glm`) match those produced in Python (`statsmodels`) exactly. An additional check using an independent implementation of the logistic likelihood (built on `scipy.optimize`) and a machine-learning library (`sklearn`) returned coefficients agreeing to within 0.002.*

---

*End of supplementary material.*
