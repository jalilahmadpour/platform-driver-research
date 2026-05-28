"""ماژول verification — اعتبارسنجی صحت محاسبات اقتصادسنجی.

این ماژول سه لایه اطمینان ارائه می‌دهد:

۱. Golden Tests: داده مصنوعی با ضرایب معلوم → بازیابی توسط pipeline
۲. scipy from-scratch: پیاده‌سازی مستقل logit با scipy.optimize
۳. Triangulation: مقایسه statsmodels + sklearn + scipy + R

هدف: اثبات اینکه اعداد محاسبه‌شده صحیح هستند و قابل دفاع‌اند.
"""
from research.verification.runner import run

__all__ = ["run"]
