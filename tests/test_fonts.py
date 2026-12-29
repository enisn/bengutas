"""Regression checks for the actual distributable faces. Run after ./build.sh."""

import json
from pathlib import Path
import unittest
from zipfile import ZipFile

from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[1]
METRICS = json.loads((ROOT / "src/metrics.json").read_text())
KERNING = json.loads((ROOT / "src/kerning.json").read_text())
FAMILIES = {"Display": "display", "DisplayTR": "display", "Sans": "sans"}
FORMATS = {"ttf": "ttf", "otf": "otf", "woff": "web", "woff2": "web"}


def binaries():
    for family, key in FAMILIES.items():
        for weight in ("Regular", "Bold"):
            for ext, directory in FORMATS.items():
                name = f"Bengutas{family}-{weight}.{ext}"
                yield family, key, weight, ROOT / "dist" / directory / name


def outline(font, char):
    pen = RecordingPen()
    font.getGlyphSet()[font.getBestCmap()[ord(char)]].draw(pen)
    return pen.value


def ink_rows(face, char):
    """Return the left and right extents of ink on each nonempty scanline."""
    mask, (x, y) = face.getmask2(char, anchor="ls")
    width, height = mask.size
    rows = {}
    for i in range(height):
        bounds = mask.crop((0, i, width, i + 1)).getbbox()
        if bounds:
            rows[y + i] = (x + bounds[0], x + bounds[2])
    return rows


def ink_gap(face, pair):
    """Smallest horizontal ink separation, including the shaped pair adjustment."""
    a, b = pair
    origin = face.getlength(pair) - face.getlength(b)
    left, right = ink_rows(face, a), ink_rows(face, b)
    return min(origin + right[y][0] - left[y][1] for y in left.keys() & right.keys())


class FontTests(unittest.TestCase):
    def test_coverage_and_widths(self):
        for family, key, weight, path in binaries():
            with self.subTest(file=path.name), TTFont(path) as font:
                config = METRICS["families"][key]
                glyphs = {g["glyph_name"]: g for g in config["glyphs"]}
                encoded = {g["unicode"]: g["glyph_name"] for g in glyphs.values()
                           if g["unicode"] is not None}
                self.assertTrue(set(map(ord, "Ŋŋ⁚ÇçŞşİı")) <= encoded.keys())
                cmap = font.getBestCmap()
                self.assertEqual(set(cmap), set(encoded) | {32, 160, 0x307})
                self.assertEqual({code: cmap[code] for code in encoded}, encoded)
                notices = [n.toUnicode() for n in font["name"].names if n.nameID == 0]
                self.assertTrue(notices)
                for notice in notices:
                    self.assertIn("Bengü Taş", notice)
                self.assertEqual(font["head"].unitsPerEm, METRICS["units_per_em"])
                self.assertLessEqual(font["head"].yMax, font["OS/2"].usWinAscent)
                self.assertGreaterEqual(font["head"].yMin, -font["OS/2"].usWinDescent)
                if family == "DisplayTR":
                    glyphs["i"] = glyphs.pop("i.loclTRK")
                for name, glyph in glyphs.items():
                    extra = glyph.get("bold_advance_delta", config["bold_advance_delta"]) if weight == "Bold" else 0
                    self.assertEqual(font["hmtx"][name][0], glyph["advance"] + extra, name)
                for code in (32, 160, 0x307):
                    expected = 0 if code == 0x307 else config["space_width"][weight.lower()]
                    self.assertEqual(font["hmtx"][cmap[code]][0], expected)

    def test_outlines(self):
        for _, _, _, path in binaries():
            with self.subTest(file=path.name), TTFont(path) as font:
                for char in "ÇŞçşŊŋî⁚$":
                    contours = sum(op == "moveTo" for op, _ in outline(font, char))
                    self.assertEqual(contours, {"⁚": 2, "î": 2, "$": 3}.get(char, 1), char)
                for a, b in ("⁚:", "ŊN", "ŋn"):
                    self.assertNotEqual(outline(font, a), outline(font, b))

    def test_kerning_tables(self):
        for family, key, _, path in binaries():
            with self.subTest(file=path.name), TTFont(path) as font:
                expected = {(a, b): v for a, b, v in KERNING[key]
                            if family != "DisplayTR" or "i.loclTRK" not in (a, b)}
                pairs = {}
                for lookup in font["GPOS"].table.LookupList.Lookup:
                    if lookup.LookupType != 2:
                        continue
                    for table in lookup.SubTable:
                        for left, group in zip(table.Coverage.glyphs, table.PairSet):
                            for pair in group.PairValueRecord:
                                pairs[left, pair.SecondGlyph] = pair.Value1.XAdvance
                self.assertDictEqual(pairs, expected)
                if path.suffix == ".ttf":
                    legacy = {k: v for k, v in expected.items() if "i.loclTRK" not in k}
                    self.assertDictEqual(font["kern"].kernTables[0].kernTable, legacy)

    def test_turkish_shaping(self):
        for family, _, _, path in binaries():
            if path.suffix != ".ttf":
                continue
            with self.subTest(file=path.name):
                face = ImageFont.truetype(str(path), 128, layout_engine=ImageFont.Layout.RAQM)
                dotted = bytes(face.getmask("i", language="tr"))
                dotless = bytes(face.getmask("ı", language="tr"))
                self.assertNotEqual(dotted, dotless)
                english = bytes(face.getmask("i", language="en"))
                self.assertEqual(english, dotless if family == "Display" else dotted)
                for lang in ("tr", "en"):
                    self.assertEqual(bytes(face.getmask("i\u0307", language=lang)), dotted)

    def test_spacing(self):
        # At one pixel per font unit, include kerning and measure actual ink bounds.
        for weight in ("Regular", "Bold"):
            path = ROOT / f"dist/ttf/BengutasSans-{weight}.ttf"
            face = ImageFont.truetype(str(path), METRICS["units_per_em"])
            for pair in ("TT", "rt", "ry", "QJ", "Qj", "qJ", "(J", "[J", "îî", "AA", "&/"):
                with self.subTest(weight=weight, pair=pair):
                    gap = ink_gap(face, pair)
                    self.assertGreater(gap, 0)
                    if pair in ("TT", "rt", "ry", "AA"):
                        self.assertGreaterEqual(gap, 16)

    def test_diagonal_spacing(self):
        for _, _, _, path in binaries():
            if path.suffix != ".ttf":
                continue
            with self.subTest(file=path.name):
                face = ImageFont.truetype(str(path), 1000, layout_engine=ImageFont.Layout.RAQM)
                gaps = [ink_gap(face, pair) for pair in ("VA", "AV", "VÂ", "ÂV")]
                self.assertGreaterEqual(min(gaps), 100)
                self.assertLessEqual(max(gaps), 180)
                self.assertLessEqual(max(gaps) - min(gaps), 10)
                self.assertLess(face.getlength("SAVAŞ"), face.getlength("SAVAŞ", features=["-kern"]))

    def test_sans_regular_line_widths(self):
        # Reference widths from 3.0.0 for titles that gained a line in 3.1.0.
        path = ROOT / "dist/ttf/BengutasSans-Regular.ttf"
        face = ImageFont.truetype(str(path), 1000, layout_engine=ImageFont.Layout.RAQM)
        for title, width in (
            ("Bone Through Leather", 10377),
            ("The Long Winter Trail", 9848),
            ("The Mountain Pass Vigil", 10957),
            ("Ulu Bozkır (Main Theme)", 11299),
        ):
            with self.subTest(title=title):
                self.assertAlmostEqual(face.getlength(title), width, delta=1)

    def test_specimen_and_download(self):
        page = (ROOT / "docs/index.html").read_text()
        data = page.split("const glyphsData = ", 1)[1]
        inspector, _ = json.JSONDecoder().raw_decode(data)
        for glyph in inspector:
            self.assertEqual(ord(glyph["char"]), glyph["code"])
            self.assertEqual(glyph["hex"], f'U+{glyph["code"]:04X}')
        for key in set(FAMILIES.values()):
            codes = [g["unicode"] for g in METRICS["families"][key]["glyphs"]]
            self.assertCountEqual([ord(g["char"]) for g in inspector], [c for c in codes if c])
        with ZipFile(ROOT / "docs/bengutas-fonts.zip") as bundle:
            paths = [path for _, _, _, path in binaries()]
            self.assertCountEqual(bundle.namelist(), [p.relative_to(ROOT).as_posix() for p in paths])
            for path in paths:
                content = path.read_bytes()
                self.assertEqual(bundle.read(path.relative_to(ROOT).as_posix()), content, path.name)
                if path.suffix in (".ttf", ".woff2"):
                    self.assertEqual((ROOT / "docs" / path.name).read_bytes(), content, path.name)
