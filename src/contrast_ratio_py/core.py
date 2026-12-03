"""Core WCAG contrast ratio calculations.

All functions accept colors as a 3-tuple of integers in the range 0-255,
representing sRGB channels in the order (red, green, blue).

The relative luminance formula follows WCAG 2.1:
https://www.w3.org/TR/WCAG21/#dfn-relative-luminance

The contrast ratio formula follows WCAG 2.1:
https://www.w3.org/TR/WCAG21/#dfn-contrast-ratio
"""

from typing import Tuple

# WCAG 2.1 minimum contrast ratio thresholds.
AA_NORMAL = 4.5
AA_LARGE = 3.0
AAA_NORMAL = 7.0
AAA_LARGE = 4.5

Color = Tuple[int, int, int]


def _validate_channel(value: int, name: str) -> None:
    """Raise ValueError if value is not an int in [0, 255]."""
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{name} must be an int, got {type(value).__name__}")
    if not 0 <= value <= 255:
        raise ValueError(f"{name} must be in 0..255, got {value}")


def _validate_color(color: Color) -> None:
    """Validate a 3-tuple of sRGB channel values."""
    if not isinstance(color, tuple) or len(color) != 3:
        raise TypeError("color must be a 3-tuple of ints (r, g, b)")
    for i, channel in enumerate(color):
        _validate_channel(channel, f"channel {i}")


def _srgb_channel_to_linear(value: int) -> float:
    """Convert an 8-bit sRGB channel to linear light.

    We divide by 255 rather than 256 because 255 is the maximum representable
    value, and the WCAG formula expects a normalized value in [0, 1].
    """
    c = value / 255.0
    if c <= 0.03928:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(color: Color) -> float:
    """Return the WCAG relative luminance of an sRGB color.

    The result is in the range [0.0, 1.0]. Raises TypeError or ValueError
    for malformed colors.
    """
    _validate_color(color)
    r, g, b = color
    return (
        0.2126 * _srgb_channel_to_linear(r)
        + 0.7152 * _srgb_channel_to_linear(g)
        + 0.0722 * _srgb_channel_to_linear(b)
    )


def contrast_ratio(color1: Color, color2: Color) -> float:
    """Return the WCAG contrast ratio between two sRGB colors.

    The ratio is symmetric: contrast_ratio(a, b) == contrast_ratio(b, a).
    The result is in the range [1.0, 21.0]. Raises TypeError or ValueError
    for malformed colors.
    """
    l1 = relative_luminance(color1)
    l2 = relative_luminance(color2)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def passes_aa(color1: Color, color2: Color, large_text: bool = False) -> bool:
    """Return True if the contrast ratio meets the WCAG AA threshold.

    For normal text the threshold is 4.5; for large text it is 3.0.
    """
    threshold = AA_LARGE if large_text else AA_NORMAL
    return contrast_ratio(color1, color2) >= threshold


def passes_aaa(color1: Color, color2: Color, large_text: bool = False) -> bool:
    """Return True if the contrast ratio meets the WCAG AAA threshold.

    For normal text the threshold is 7.0; for large text it is 4.5.
    """
    threshold = AAA_LARGE if large_text else AAA_NORMAL
    return contrast_ratio(color1, color2) >= threshold
