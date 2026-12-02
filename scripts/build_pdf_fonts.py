"""Merge Noto Sans (Latin) and Noto Sans Tamil into one font per weight for the PDF report.

fpdf2's fallback fonts do not work together with text shaping, and Tamil needs shaping,
so the report uses a single font that has both scripts. Fonts: SIL Open Font License 1.1.
Run: python scripts/build_pdf_fonts.py
"""

import pathlib

from fontTools.merge import Merger

FONTS = pathlib.Path(__file__).resolve().parents[1] / "tamil_josiyam" / "ui" / "assets" / "fonts"

for weight in ("Regular", "Bold"):
    merged = Merger().merge([str(FONTS / f"NotoSans-{weight}.ttf"), str(FONTS / f"NotoSansTamil-{weight}.ttf")])
    merged.save(str(FONTS / f"JosiyamReport-{weight}.ttf"))
    print("wrote", f"JosiyamReport-{weight}.ttf")
