"""
contrast_ratio_py: WCAG contrast ratio calculations.

This package provides functions to compute relative luminance and contrast
ratios per the WCAG 2.1 definition, and to check pass/fail against the AA
and AAA thresholds for normal and large text.
"""

from .core import (
    relative_luminance,
    contrast_ratio,
    passes_aa,
    passes_aaa,
    AA_NORMAL,
    AA_LARGE,
    AAA_NORMAL,
    AAA_LARGE,
)

__all__ = [
    "relative_luminance",
    "contrast_ratio",
    "passes_aa",
    "passes_aaa",
    "AA_NORMAL",
    "AA_LARGE",
    "AAA_NORMAL",
    "AAA_LARGE",
]
