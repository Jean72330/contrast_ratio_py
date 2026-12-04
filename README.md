# contrast_ratio_py

Compute WCAG 2.1 relative luminance and contrast ratios, and check colors
against the AA and AAA thresholds for normal and large text.

```python
from contrast_ratio_py import contrast_ratio, passes_aa, passes_aaa

black = (0, 0, 0)
white = (255, 255, 255)

ratio = contrast_ratio(black, white)
print(ratio)               # 21.0
print(passes_aa(black, white))            # True
print(passes_aa(black, white, large_text=True))  # True
print(passes_aaa(black, white))           # True
print(passes_aaa((0x5A, 0x5A, 0x5A), white))  # False
```

## Why this exists

WCAG contrast checks are small but easy to get subtly wrong: the sRGB
linearization uses a piecewise function with a 0.03928 breakpoint, the
coefficients are fixed at 0.2126/0.7152/0.0722, and the ratio is
`(L1 + 0.05) / (L2 + 0.05)` with the lighter color first. This library
implements exactly that, with no dependencies, so the result is the same
number a browser or audit tool reports. The trade-off is that it only
accepts 3-tuple sRGB colors; it does not parse hex strings, named colors,
or alpha. That keeps the API small and the validation strict.

## API

All color arguments are 3-tuples of ints in `0..255` in the order
`(red, green, blue)`. Invalid types raise `TypeError`; out-of-range
channels raise `ValueError`.

- `relative_luminance(color) -> float` — WCAG relative luminance in `[0.0, 1.0]`.
- `contrast_ratio(color1, color2) -> float` — symmetric ratio in `[1.0, 21.0]`.
- `passes_aa(color1, color2, large_text=False) -> bool` — `>= 4.5` normal, `>= 3.0` large.
- `passes_aaa(color1, color2, large_text=False) -> bool` — `>= 7.0` normal, `>= 4.5` large.
- `AA_NORMAL`, `AA_LARGE`, `AAA_NORMAL`, `AAA_LARGE` — the threshold constants above.

## Edge case to know about

The thresholds are inclusive and the ratios are floats. A color pair that
sits exactly on a threshold, like `#767676` on white at roughly 4.54, passes
AA normal text, while `#777777` at roughly 4.478 fails it. Rounding the
ratio before comparing would flip those two cases, so the comparison uses
the full-precision ratio.
