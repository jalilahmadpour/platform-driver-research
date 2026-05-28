"""
reproduce_main_results.py
==========================
Reproduce the main econometric results of Article 1 from the public dataset.

This script loads the English-coded CSV, fits the M2 binary logistic
regression, and prints coefficients with significance — matching Table 1
of the article to 4-decimal precision.

Usage:
    python code/analysis/reproduce_main_results.py

Expected output: M2 coefficients matching the published table.

Requirements:
    pip install -r code/requirements.txt
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

# Configuration
RANDOM_SEED = 1404
DATA_PATH = Path(__file__).parents[2] / "data" / "processed" / "tehran_drivers_english_coded.csv"


def main() -> None:
    print("=" * 70)
    print("Article 1 — Main Results Reproduction")
    print("=" * 70)
    print(f"\nLoading data from: {DATA_PATH}")

    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. "
            "Make sure you're running from the repository root."
        )

    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} rows × {len(df.columns)} columns")

    # ------------------------------------------------------------------
    # Construct the analytic dataset for M2 (binary logit of exit intention)
    # ------------------------------------------------------------------
    # Dependent variable: definite exit intention
    # (drivers who answered "Definitely would leave" = code 5)
    y_full = (df["exit_intent_code"] == 5).astype("Int64")

    # Predictors
    # Note: 'fulltime' is derived from the label column because the raw
    # work_type categorisation has three levels that we collapse to binary
    # (full-time = primary AND >40h/week) for the regression.
    fulltime_flag = df["work_type_label"].str.contains("full-time", na=False).astype(int)
    # Platform: 1 if uses both, 0 otherwise
    both_platforms = (df["platform_label"] == "Both").astype(int)

    predictors = pd.DataFrame({
        "expectation_gap": pd.to_numeric(df["idx_expectation_gap"], errors="coerce"),
        "perceived_justice": pd.to_numeric(df["overall_justice_code"], errors="coerce"),
        "income_uncertainty": pd.to_numeric(df["idx_gharar"], errors="coerce"),
        "work_dignity": pd.to_numeric(df["idx_dignity"], errors="coerce"),
        "income_level": pd.to_numeric(df["income_avg_monthly_code"], errors="coerce"),
        "age": pd.to_numeric(df["age_band_code"], errors="coerce"),
        "experience": pd.to_numeric(df["experience_band_code"], errors="coerce"),
        "uses_both_platforms": both_platforms,
        "fulltime": fulltime_flag,
    })

    analytic = pd.concat([y_full.rename("exit_definite"), predictors], axis=1).dropna()
    n = len(analytic)
    print(f"\nAnalytic sample (complete cases): n = {n}")
    print(f"Positive cases (definite exit): {analytic['exit_definite'].sum()} "
          f"({100 * analytic['exit_definite'].mean():.1f}%)")

    # ------------------------------------------------------------------
    # Fit M2: Binary Logistic Regression
    # ------------------------------------------------------------------
    y = analytic["exit_definite"].astype(int)
    X = analytic.drop(columns=["exit_definite"]).astype(float)
    X = sm.add_constant(X)

    print("\nFitting M2 (binary logit)...")
    model = sm.Logit(y, X).fit(disp=False, maxiter=200)

    # ------------------------------------------------------------------
    # Report
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("M2: Binary logistic regression of definite exit intention")
    print("=" * 70)
    print(f"\n{'Variable':<22}{'Coefficient':>13}{'Odds ratio':>13}{'p-value':>11}{'':>4}")
    print("-" * 65)

    for var in X.columns:
        coef = model.params[var]
        pval = model.pvalues[var]
        or_val = np.exp(coef)
        stars = "***" if pval < 0.001 else ("**" if pval < 0.01 else ("*" if pval < 0.05 else ""))
        print(f"{var:<22}{coef:>13.4f}{or_val:>13.4f}{pval:>11.4f}  {stars}")

    print("-" * 65)
    print(f"{'n':<22}{n:>13}")
    print(f"{'McFadden pseudo-R²':<22}{model.prsquared:>13.4f}")

    # AUC
    from sklearn.metrics import roc_auc_score
    pred = model.predict(X)
    auc = roc_auc_score(y, pred)
    print(f"{'AUC':<22}{auc:>13.4f}")

    print("\n" + "=" * 70)
    print("Significance: *** p<0.001, ** p<0.01, * p<0.05")
    print("Compare to Table 1 of the article.")
    print("=" * 70)


if __name__ == "__main__":
    np.random.seed(RANDOM_SEED)
    main()
