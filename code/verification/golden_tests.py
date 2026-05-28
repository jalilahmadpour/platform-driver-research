"""Golden Tests — داده مصنوعی با ضرایب معلوم.

منطق:
1. ضرایب β را از قبل تعیین می‌کنیم (مثلاً justice=-0.5, gharar=+0.3)
2. داده مصنوعی X می‌سازیم
3. y را از مدل لجستیک با همان β تولید می‌کنیم
4. مدل را روی (X, y) برازش می‌کنیم
5. اگر β بازیابی‌شده ≈ β اصلی، یعنی موتور محاسباتی درست است

این استاندارد طلایی تأیید صحت نرم‌افزار آماری است.
"""
from __future__ import annotations

import logging
from typing import Any

import numpy as np

logger = logging.getLogger(__name__)


def generate_synthetic_binary_data(
    n: int = 2000,
    true_coefs: dict[str, float] | None = None,
    seed: int = 1404,
) -> tuple[np.ndarray, np.ndarray, dict[str, float], list[str]]:
    """تولید داده مصنوعی برای Binary Logit با ضرایب معلوم.

    Returns:
        X: ماتریس predictors (با ستون ثابت)
        y: بردار دودویی
        true_coefs: ضرایب واقعی (شامل intercept)
        var_names: نام متغیرها
    """
    if true_coefs is None:
        true_coefs = {
            'intercept': 0.5,
            'justice': -0.50,    # شبیه M2 واقعی
            'gharar': 0.30,
            'dignity': -0.60,
            'income': 0.02,
        }

    rng = np.random.default_rng(seed)
    var_names = [k for k in true_coefs if k != 'intercept']
    k = len(var_names)

    # تولید X با توزیع‌های واقع‌گرایانه
    X_raw = np.column_stack([
        rng.normal(2.0, 0.8, n),    # justice (Likert-like)
        rng.normal(3.0, 1.0, n),    # gharar
        rng.normal(1.5, 0.7, n),    # dignity
        rng.normal(20, 8, n),       # income
    ])

    # محاسبه linear predictor
    beta = np.array([true_coefs[v] for v in var_names])
    linear = true_coefs['intercept'] + X_raw @ beta

    # احتمال و تولید y
    prob = 1 / (1 + np.exp(-linear))
    y = (rng.uniform(0, 1, n) < prob).astype(int)

    # افزودن ستون ثابت
    X = np.column_stack([np.ones(n), X_raw])

    return X, y, true_coefs, var_names


def generate_synthetic_ordinal_data(
    n: int = 2000,
    true_coefs: dict[str, float] | None = None,
    n_categories: int = 5,
    seed: int = 1404,
) -> tuple[np.ndarray, np.ndarray, dict[str, float], list[str]]:
    """تولید داده مصنوعی برای Ordered Logit با ضرایب معلوم."""
    if true_coefs is None:
        true_coefs = {
            'transparency': 0.40,
            'income': 0.03,
            'expectation_gap': -0.80,
        }

    rng = np.random.default_rng(seed)
    var_names = list(true_coefs.keys())

    X = np.column_stack([
        rng.normal(2.0, 0.5, n),    # transparency
        rng.normal(20, 8, n),       # income
        rng.normal(0.2, 0.2, n),    # expectation_gap
    ])

    beta = np.array([true_coefs[v] for v in var_names])
    latent = X @ beta + rng.logistic(0, 1, n)

    # تقسیم latent به n_categories با cut-points
    cuts = np.quantile(latent, np.linspace(0, 1, n_categories + 1)[1:-1])
    y = np.digitize(latent, cuts) + 1  # رتبه‌ها از ۱

    return X, y, true_coefs, var_names


def run_binary_golden_test(tolerance: float = 0.15) -> dict[str, Any]:
    """اجرای Golden Test برای Binary Logit.

    Args:
        tolerance: حداکثر تفاوت نسبی قابل قبول بین β واقعی و بازیابی‌شده

    Returns:
        نتیجه تست شامل ضرایب واقعی، بازیابی‌شده، و verdict
    """
    try:
        import statsmodels.api as sm
        from statsmodels.discrete.discrete_model import Logit
    except ImportError:
        return {"status": "skipped", "reason": "statsmodels_unavailable"}

    # n بزرگ‌تر برای کاهش sampling noise در بازیابی ضرایب
    X, y, true_coefs, var_names = generate_synthetic_binary_data(n=20000)

    # برازش با statsmodels (همان موتور pipeline)
    model = Logit(y, X)
    res = model.fit(disp=False, maxiter=200)

    all_names = ['intercept'] + var_names
    recovered = {name: float(res.params[i]) for i, name in enumerate(all_names)}

    # مقایسه — برای ضرایب بزرگ از خطای نسبی، برای ضرایب کوچک از خطای مطلق
    # دلیل: ضریب ۰.۰۲ با خطای مطلق ۰.۰۱ → خطای نسبی ۵۰٪ ولی عملاً دقیق است
    comparison = []
    max_rel_err = 0.0
    all_pass = True
    for name in all_names:
        true_val = true_coefs[name]
        rec_val = recovered[name]
        abs_err = abs(true_val - rec_val)
        # برای ضرایب کوچک (|β| < 0.1)، معیار خطای مطلق < 0.03
        if abs(true_val) < 0.1:
            passed = abs_err < 0.03
            rel_err = abs_err  # نمایش خطای مطلق
            err_type = 'abs'
        else:
            rel_err = abs_err / abs(true_val)
            passed = rel_err < tolerance
            err_type = 'rel'
            max_rel_err = max(max_rel_err, rel_err)
        all_pass = all_pass and passed
        comparison.append({
            'variable': name,
            'true_beta': round(true_val, 4),
            'recovered_beta': round(rec_val, 4),
            'abs_error': round(abs_err, 4),
            'rel_error_pct': round(100 * rel_err, 2) if err_type == 'rel' else f'{abs_err:.4f} (abs)',
            'pass': '✓' if passed else '✗',
        })

    return {
        "status": "ok",
        "test_type": "binary_logit_golden",
        "n_synthetic": 20000,
        "tolerance_pct": round(100 * tolerance, 1),
        "max_rel_error_pct": round(100 * max_rel_err, 2),
        "verdict": "PASS ✓" if all_pass else "FAIL ✗",
        "all_pass": all_pass,
        "comparison": comparison,
        "interpretation": (
            "داده مصنوعی با ضرایب معلوم ساخته شد. اگر موتور برازش بتواند "
            f"این ضرایب را در محدوده {100*tolerance:.0f}٪ (نسبی) یا ۰.۰۳ (مطلق برای ضرایب کوچک) "
            "بازیابی کند، یعنی محاسبات Logit صحیح است. " +
            (f"نتیجه: همه ضرایب بازیابی شدند (حداکثر خطای نسبی {100*max_rel_err:.1f}٪)."
             if all_pass else "هشدار: برخی ضرایب بازیابی نشدند.")
        ),
    }


def run_ordinal_golden_test(tolerance: float = 0.20) -> dict[str, Any]:
    """اجرای Golden Test برای Ordered Logit."""
    try:
        from statsmodels.miscmodels.ordinal_model import OrderedModel
    except ImportError:
        return {"status": "skipped", "reason": "statsmodels_unavailable"}

    X, y, true_coefs, var_names = generate_synthetic_ordinal_data(n=20000)

    import pandas as pd
    X_df = pd.DataFrame(X, columns=var_names)
    y_s = pd.Series(y)

    try:
        model = OrderedModel(y_s, X_df, distr='logit')
        res = model.fit(method='bfgs', disp=False, maxiter=200)
    except Exception as e:
        return {"status": "failed", "reason": str(e)}

    recovered = {name: float(res.params[name]) for name in var_names}

    comparison = []
    max_rel_err = 0.0
    all_pass = True
    for name in var_names:
        true_val = true_coefs[name]
        rec_val = recovered[name]
        abs_err = abs(true_val - rec_val)
        if abs(true_val) < 0.1:
            passed = abs_err < 0.03
            rel_err = abs_err
            err_display = f'{abs_err:.4f} (abs)'
        else:
            rel_err = abs_err / abs(true_val)
            passed = rel_err < tolerance
            max_rel_err = max(max_rel_err, rel_err)
            err_display = round(100 * rel_err, 2)
        all_pass = all_pass and passed
        comparison.append({
            'variable': name,
            'true_beta': round(true_val, 4),
            'recovered_beta': round(rec_val, 4),
            'abs_error': round(abs_err, 4),
            'rel_error_pct': err_display,
            'pass': '✓' if passed else '✗',
        })

    return {
        "status": "ok",
        "test_type": "ordered_logit_golden",
        "n_synthetic": 20000,
        "tolerance_pct": round(100 * tolerance, 1),
        "max_rel_error_pct": round(100 * max_rel_err, 2),
        "verdict": "PASS ✓" if all_pass else "FAIL ✗",
        "all_pass": all_pass,
        "comparison": comparison,
        "interpretation": (
            "داده مصنوعی ترتیبی با ضرایب معلوم ساخته شد. بازیابی موفق ضرایب "
            "تأیید می‌کند که موتور Ordered Logit صحیح کار می‌کند."
        ),
    }
