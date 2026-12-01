import fontforge
import json
import os
import shutil
import tempfile

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SRC_DIR)
GLYPHS_DIR = os.path.join(SRC_DIR, "glyphs")
METRICS_PATH = os.path.join(SRC_DIR, "metrics.json")
KERNING_PATH = os.path.join(SRC_DIR, "kerning.json")
DIST_DIR = os.path.join(PROJECT_DIR, "dist")
DOCS_DIR = os.path.join(PROJECT_DIR, "docs")

os.makedirs(os.path.join(DIST_DIR, "ttf"), exist_ok=True)
os.makedirs(os.path.join(DIST_DIR, "otf"), exist_ok=True)
os.makedirs(os.path.join(DIST_DIR, "web"), exist_ok=True)
os.makedirs(DOCS_DIR, exist_ok=True)

NOTDEF_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">
  <path d="M 60 100 H 440 V 800 H 60 Z M 110 150 V 750 H 390 V 150 Z" />
</svg>'''

# Display renders lowercase as petite small-caps. A small capital I never carries
# a dot in Latin typography (petite-cap j is already dotless), so the default
# `i` is the dotless petite cap (`U+0069_i.svg`). The dotted petite cap drawn in
# `i.loclTRK.svg` is kept as the unencoded glyph `i.loclTRK` and substituted back
# in by the OpenType `locl` feature for Turkic languages.
TURKIC_LANGS = ["TRK", "AZE", "CRT", "KAZ", "TAT"]


def build_ot_fea(has_locl_trk=False, kern_pairs=None, present_glyphs=None):
    systems = "\n".join(f"languagesystem latn {l};" for l in TURKIC_LANGS) if has_locl_trk else ""
    locl_block = ""
    if has_locl_trk:
        rules = "\n".join(f"  language {l} exclude_dflt;\n  sub i by i.loclTRK;" for l in TURKIC_LANGS)
        locl_block = f"""
feature locl {{
  script latn;
{rules}
}} locl;
"""
    ccmp_rules = (
        "  sub i uni0307 by i.loclTRK;\n  sub i.loclTRK uni0307 by i.loclTRK;"
        if has_locl_trk
        else "  sub i uni0307 by i;"
    )

    kern_block = ""
    if kern_pairs and present_glyphs:
        valid_lines = [
            f"  pos {a} {b} {val};"
            for a, b, val in kern_pairs
            if a in present_glyphs and b in present_glyphs
        ]
        if valid_lines:
            kern_block = "\nfeature kern {\n" + "\n".join(valid_lines) + "\n} kern;\n"

    return f"""languagesystem DFLT dflt;
languagesystem latn dflt;
{systems}
{locl_block}
feature ccmp {{
{ccmp_rules}
}} ccmp;
{kern_block}"""


def load_source_config():
    with open(METRICS_PATH, "r", encoding="utf-8") as f:
        metrics = json.load(f)
    with open(KERNING_PATH, "r", encoding="utf-8") as f:
        kerning = json.load(f)
    return metrics, kerning


def import_svg_glyph(font, unicode_val, glyph_name, svg_path, adv, is_bold,
                     bold_weight_delta, bold_advance_delta, sc_weight_delta):
    g = font.createChar(unicode_val if unicode_val is not None else -1, glyph_name)
    g.importOutlines(svg_path)
    g.width = adv + (bold_advance_delta if is_bold else 0)
    g.removeOverlap()
    g.correctDirection()

    if not is_bold:
        if sc_weight_delta > 0:
            g.changeWeight(sc_weight_delta, "auto", 0, 0, "auto")
            g.round()
            g.removeOverlap()
            g.correctDirection()
    else:
        delta = bold_weight_delta + (4 if sc_weight_delta > 0 else 0)
        g.changeWeight(delta, "auto", 0, 0, "auto")
        g.round()
        g.removeOverlap()
        clean_layer = fontforge.layer()
        for c in g.foreground:
            bb = c.boundingBox()
            if len(c) >= 3 and (bb[2] - bb[0]) >= 4 and (bb[3] - bb[1]) >= 4:
                clean_layer += c
        g.foreground = clean_layer
        g.correctDirection()
    return g


def compile_family(family_key, metrics, kerning, is_display=False, turkish_default=False):
    """
    turkish_default=True builds the "Bengutas Display TR" variant: the dotted
    petite-cap i is the default glyph, for engines that do not honor the
    OpenType `locl` feature (e.g. Unity TextMeshPro).
    """
    fam_cfg = metrics["families"].get(family_key)
    if not fam_cfg:
        print(f"Warning: No metrics entry found for {family_key}!")
        return

    family_glyphs_dir = os.path.join(GLYPHS_DIR, family_key)
    glyph_entries = fam_cfg["glyphs"]
    bold_weight_delta = int(fam_cfg.get("bold_weight_delta", 32))
    bold_advance_delta = int(fam_cfg.get("bold_advance_delta", 30))
    space_widths = fam_cfg.get("space_width", {"regular": 280, "bold": 300})
    kern_pairs = kerning.get(family_key, [])

    family_name = "Bengutas Display" if is_display else "Bengutas Sans"
    ps_prefix = "BengutasDisplay" if is_display else "BengutasSans"
    if turkish_default:
        family_name += " TR"
        ps_prefix += "TR"

    locl_entry = next((e for e in glyph_entries if e["glyph_name"] == "i.loclTRK"), None)

    for weight_name, is_bold in [("Regular", False), ("Bold", True)]:
        font = fontforge.font()
        font.fontname = f"{ps_prefix}-{weight_name}"
        font.familyname = family_name
        font.fullname = f"{family_name} {weight_name}"
        font.weight = weight_name
        font.version = metrics.get("version", "3.000")
        font.copyright = (
            "Copyright (c) 2026 Bengü Taş Type Project. Licensed under the SIL Open Font License, "
            "Version 1.1 (Reserved Font Names: 'Bengü Taş', 'Bengutas')."
        )

        # Professional 1000 UPM Typographic Metrics
        font.em = int(metrics.get("units_per_em", 1000))
        font.ascent = int(metrics.get("ascent", 800))
        font.descent = int(metrics.get("descent", 200))

        font.os2_typoascent_add = 0
        font.os2_typodescent_add = 0
        font.hhea_ascent_add = 0
        font.hhea_descent_add = 0
        font.os2_winascent_add = 0
        font.os2_windescent_add = 0

        font.os2_typoascent = font.ascent
        font.os2_typodescent = -font.descent
        font.os2_typolinegap = 0
        font.os2_use_typo_metrics = 1

        font.hhea_ascent = font.ascent
        font.hhea_descent = -font.descent
        font.hhea_linegap = 0

        font.os2_winascent = int(metrics.get("win_ascent", 950))
        font.os2_windescent = int(metrics.get("win_descent", 250))
        font.os2_weight = 700 if is_bold else 400

        temp_dir = tempfile.mkdtemp(prefix="ff_build_svg_")
        present_glyphs = set()

        try:
            for entry in glyph_entries:
                u = entry["unicode"]
                gname = entry["glyph_name"]

                # Handle Display `i` vs `i.loclTRK` cleanly:
                # - In Bengutas Display TR, encoded U+0069 uses `i.loclTRK.svg` directly,
                #   and unencoded `i.loclTRK` is omitted.
                # - In Bengutas Display, encoded U+0069 uses `U+0069_i.svg` (dotless),
                #   and unencoded `i.loclTRK` uses `i.loclTRK.svg` (dotted).
                if is_display and gname == "i.loclTRK" and turkish_default:
                    continue

                if is_display and u == 0x69 and turkish_default and locl_entry:
                    svg_file = locl_entry["file"]
                    adv = int(locl_entry["advance"])
                    sc_delta = int(locl_entry.get("small_cap_weight_delta", 0))
                else:
                    svg_file = entry["file"]
                    adv = int(entry["advance"])
                    sc_delta = int(entry.get("small_cap_weight_delta", 0))

                svg_path = os.path.join(family_glyphs_dir, svg_file)
                import_svg_glyph(
                    font=font,
                    unicode_val=u,
                    glyph_name=gname,
                    svg_path=svg_path,
                    adv=adv,
                    is_bold=is_bold,
                    bold_weight_delta=bold_weight_delta,
                    bold_advance_delta=bold_advance_delta,
                    sc_weight_delta=sc_delta,
                )
                present_glyphs.add(gname)

            # Zero-width U+0307 (COMBINING DOT ABOVE) + OpenType ccmp ligature:
            # Prevents fallback-font double dots when CSS text-transform: lowercase decomposes İ.
            comb_dot = font.createChar(0x0307, "uni0307")
            comb_dot.width = 0
            present_glyphs.add("uni0307")

            has_locl_trk = bool(is_display and locl_entry and not turkish_default)
            fea_p = os.path.join(temp_dir, "features.fea")
            with open(fea_p, "w", encoding="utf-8") as tf:
                tf.write(build_ot_fea(
                    has_locl_trk=has_locl_trk,
                    kern_pairs=kern_pairs,
                    present_glyphs=present_glyphs,
                ))
            font.mergeFeature(fea_p)

            # Space & non-breaking space
            sp_w = int(space_widths["bold"] if is_bold else space_widths["regular"])
            for sp_code, sp_name in [(32, "space"), (160, "nbspace")]:
                sp = font.createChar(sp_code, sp_name)
                sp.width = sp_w

            # .notdef fallback
            notdef_path = os.path.join(temp_dir, "notdef.svg")
            with open(notdef_path, "w", encoding="utf-8") as tf:
                tf.write(NOTDEF_SVG)
            notdef = font.createChar(-1, ".notdef")
            notdef.importOutlines(notdef_path)
            notdef.width = 500
            notdef.removeOverlap()
            notdef.correctDirection()

            # Generate binary formats
            ttf_p = os.path.join(DIST_DIR, "ttf", f"{font.fontname}.ttf")
            otf_p = os.path.join(DIST_DIR, "otf", f"{font.fontname}.otf")
            woff_p = os.path.join(DIST_DIR, "web", f"{font.fontname}.woff")
            woff2_p = os.path.join(DIST_DIR, "web", f"{font.fontname}.woff2")

            font.generate(ttf_p, flags=("opentype", "old-kern"))
            font.generate(otf_p, flags=("opentype",))
            font.generate(woff_p, flags=("opentype",))
            try:
                font.generate(woff2_p, flags=("opentype",))
            except Exception as exc:
                print(f"Warning: woff2 generation failed for {font.fontname}: {exc}")

            # Copy to docs for web specimen
            if os.path.exists(woff2_p):
                shutil.copy(woff2_p, os.path.join(DOCS_DIR, f"{font.fontname}.woff2"))
            shutil.copy(ttf_p, os.path.join(DOCS_DIR, f"{font.fontname}.ttf"))

            print(f"✓ Built {font.fontname} v{font.version} ({len(present_glyphs)} glyphs from src/glyphs/{family_key})")

        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    print(f"=== BENGÜ TAŞ COMPILER: Reading Multi-SVG Source from {GLYPHS_DIR} ===")
    metrics_cfg, kerning_cfg = load_source_config()
    print(
        f"Loaded {len(metrics_cfg['families']['display']['glyphs'])} Display glyphs "
        f"and {len(metrics_cfg['families']['sans']['glyphs'])} Sans glyphs."
    )

    compile_family("display", metrics_cfg, kerning_cfg, is_display=True, turkish_default=False)
    compile_family("display", metrics_cfg, kerning_cfg, is_display=True, turkish_default=True)
    compile_family("sans", metrics_cfg, kerning_cfg, is_display=False, turkish_default=False)
    print("=== All fonts built from Multi-SVG sources successfully! ===")
