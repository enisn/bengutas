"""Run with fontforge -lang=py -script tests/validate_outlines.py after a build."""

from pathlib import Path

import fontforge

# FontForge glyph.validate flags for open contours, intersections and wrong winding.
CONTOUR_ERRORS = 0x02 | 0x04 | 0x08
dist = Path(__file__).resolve().parents[1] / "dist"
files = sorted(p for p in dist.glob("*/*") if p.suffix in {".ttf", ".otf", ".woff", ".woff2"})
if not files:
    raise RuntimeError("No compiled fonts found in dist/")
errors = []
for path in files:
    font = fontforge.open(str(path))
    try:
        for glyph in font.glyphs():
            flags = glyph.validate(True) & CONTOUR_ERRORS
            if flags:
                errors.append(f"{path.name} {glyph.glyphname} (flags {flags:#x})")
    finally:
        font.close()
if errors:
    raise RuntimeError("Invalid outlines in " + ", ".join(errors))
print(f"Checked outlines in {len(files)} fonts")
