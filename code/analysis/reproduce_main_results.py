"""
reproduce_main_results.py
=========================
Reproduce the main econometric result (Model M2) of Article 1 from the
public English-coded dataset.

Fits the binary logistic regression of definite exit intention on the three
perceptual constructs plus controls, and prints coefficients with significance
— matching Table 1 of the article.

Usage:
    python code/analysis/reproduce_main_results.py

Requirements:
    pip install -r code/requirements.txt
"""

from __future__ import annotations
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

RANDOM_SEED = 1404
DATA_PATH = Path(__file__).parents[2] / "data" / "processed" / "tehran_drivers_english_coded.csv"


def main() -> None:
    print("=" * 70)
    print("Article 1 — Main Results Reproduction (Model M2)")
    print("=" * 70)
    print(f"\nLoading: {DATA_PATH}")
    if not DATA_PATH.is_file():
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}. Run from the repository root.")

    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} rows × {len(df.columns)} columns")

    # Dependent variable: definite exit intention (code 5 = "Definitely would leave")
    y_full = (df["exit_intent_code"] == 5).astype("Int64")

    # 'fulltime' = primary AND >40h/week ONLY.
    # Must match the exact label, not substring "full-time" (which also
    # appears in "not full-time"). This mirrors the schema's canonical mapping.
    fulltime = (df["work_type_label"] == "Primary, full-time (>40h/week)").astype(int)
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
        "fulltime": fulltime,
    })

    analytic = pd.concat([y_full.rename("exit_definite"), predictors], axis=1).dropna()
    n = len(analytic)
    print(f"\nAnalytic sample (complete cases): n = {n}")
    print(f"Definite-exit cases: {int(analytic['exit_definite'].sum())} "
          f"({100 * analytic['exit_definite'].mean():.1f}%)")

    y = analytic["exit_definite"].astype(int)
    X = sm.add_constant(analytic.drop(columns=["exit_definite"]).astype(float))

    print("\nFitting M2 (binary logit)...")
    model = sm.Logit(y, X).fit(disp=False, maxiter=200)

    print("\n" + "=" * 70)
    print("M2: Binary logistic regression of definite exit intention")
    print("=" * 70)
    print(f"\n{'Variable':<22}{'Coefficient':>13}{'Odds ratio':>13}{'p-value':>11}{'':>5}")
    print("-" * 66)
    for var in X.columns:
        coef = model.params[var]
        pval = model.pvalues[var]
        stars = "***" if pval < 0.001 else ("**" if pval < 0.01 else ("*" if pval < 0.05 else ("†" if pval < 0.10 else "")))
        print(f"{var:<22}{coef:>13.4f}{np.exp(coef):>13.4f}{pval:>11.4f}  {stars}")
    print("-" * 66)
    print(f"{'n':<22}{n:>13}")
    print(f"{'McFadden pseudo-R²':<22}{model.prsquared:>13.4f}")

    from sklearn.metrics import roc_auc_score
    auc = roc_auc_score(y, model.predict(X))
    print(f"{'AUC':<22}{auc:>13.4f}")

    print("\n" + "=" * 70)
    print("Significance: *** p<0.001, ** p<0.01, * p<0.05, † p<0.10")
    print("Work dignity and income uncertainty are significant; perceived")
    print("justice is marginal in the primary sample (significant in the")
    print("broad and strict samples — see Table 2 of the article).")
    print("=" * 70)


if __name__ == "__main__":
    np.random.seed(RANDOM_SEED)
    main()
