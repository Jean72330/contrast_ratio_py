import unittest

from contrast_ratio_py import (
    relative_luminance,
    contrast_ratio,
    passes_aa,
    passes_aaa,
    AA_NORMAL,
    AA_LARGE,
    AAA_NORMAL,
    AAA_LARGE,
)


class TestRelativeLuminance(unittest.TestCase):
    def test_black(self):
        self.assertAlmostEqual(relative_luminance((0, 0, 0)), 0.0, places=10)

    def test_white(self):
        self.assertAlmostEqual(relative_luminance((255, 255, 255)), 1.0, places=10)

    def test_mid_gray(self):
        # sRGB (128,128,128) linearizes to roughly 0.21586, giving luminance
        # 0.21586 because the coefficients sum to 1.0.
        self.assertAlmostEqual(relative_luminance((128, 128, 128)), 0.2158605, places=6)

    def test_red(self):
        # Pure red has luminance equal to the red coefficient 0.2126.
        self.assertAlmostEqual(relative_luminance((255, 0, 0)), 0.2126, places=6)

    def test_green(self):
        self.assertAlmostEqual(relative_luminance((0, 255, 0)), 0.7152, places=6)

    def test_blue(self):
        self.assertAlmostEqual(relative_luminance((0, 0, 255)), 0.0722, places=6)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            relative_luminance((0, 0, "255"))

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            relative_luminance((0, 0, 256))

    def test_invalid_shape(self):
        with self.assertRaises(TypeError):
            relative_luminance((0, 0))


class TestContrastRatio(unittest.TestCase):
    def test_black_white(self):
        self.assertAlmostEqual(contrast_ratio((0, 0, 0), (255, 255, 255)), 21.0, places=6)

    def test_symmetric(self):
        a = contrast_ratio((12, 34, 56), (200, 210, 220))
        b = contrast_ratio((200, 210, 220), (12, 34, 56))
        self.assertAlmostEqual(a, b, places=12)

    def test_same_color(self):
        self.assertAlmostEqual(contrast_ratio((100, 150, 200), (100, 150, 200)), 1.0, places=12)

    def test_known_pair(self):
        # #777777 on #ffffff is a classic borderline AA case.
        ratio = contrast_ratio((0x77, 0x77, 0x77), (0xFF, 0xFF, 0xFF))
        self.assertAlmostEqual(ratio, 4.478089, places=5)

    def test_invalid_color(self):
        with self.assertRaises(ValueError):
            contrast_ratio((0, 0, 0), (0, 0, -1))


class TestPassesAA(unittest.TestCase):
    def test_black_white_normal(self):
        self.assertTrue(passes_aa((0, 0, 0), (255, 255, 255)))

    def test_black_white_large(self):
        self.assertTrue(passes_aa((0, 0, 0), (255, 255, 255), large_text=True))

    def test_borderline_normal(self):
        # #767676 on white gives ~4.54, just above the 4.5 threshold.
        self.assertTrue(passes_aa((0x76, 0x76, 0x76), (0xFF, 0xFF, 0xFF)))

    def test_borderline_fail(self):
        # #777777 on white gives ~4.478, just below 4.5 for normal text,
        # but above 3.0 for large text.
        self.assertFalse(passes_aa((0x77, 0x77, 0x77), (0xFF, 0xFF, 0xFF)))
        self.assertTrue(passes_aa((0x77, 0x77, 0x77), (0xFF, 0xFF, 0xFF), large_text=True))

    def test_threshold_constants(self):
        self.assertEqual(AA_NORMAL, 4.5)
        self.assertEqual(AA_LARGE, 3.0)


class TestPassesAAA(unittest.TestCase):
    def test_black_white_normal(self):
        self.assertTrue(passes_aaa((0, 0, 0), (255, 255, 255)))

    def test_black_white_large(self):
        self.assertTrue(passes_aaa((0, 0, 0), (255, 255, 255), large_text=True))

    def test_borderline_normal(self):
        # #595959 on white gives ~7.0, just above the 7.0 threshold.
        self.assertTrue(passes_aaa((0x59, 0x59, 0x59), (0xFF, 0xFF, 0xFF)))

    def test_borderline_fail(self):
        # #5A5A5A on white gives ~6.9, below 7.0 for normal text but above 4.5
        # for large text.
        self.assertFalse(passes_aaa((0x5A, 0x5A, 0x5A), (0xFF, 0xFF, 0xFF)))
        self.assertTrue(passes_aaa((0x5A, 0x5A, 0x5A), (0xFF, 0xFF, 0xFF), large_text=True))

    def test_threshold_constants(self):
        self.assertEqual(AAA_NORMAL, 7.0)
        self.assertEqual(AAA_LARGE, 4.5)


if __name__ == "__main__":
    unittest.main()
