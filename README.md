# Bengü Taş (Bengutas)

<p align="center">
  <img src="docs/banner.png" alt="Bengü Taş Typeface Hero Banner" width="800">
</p>

<p align="center">
  <a href="https://opensource.org/licenses/OFL-1.1"><img src="https://img.shields.io/badge/License-OFL_1.1-amber.svg" alt="License: OFL-1.1"></a>
  <a href="https://enisn.github.io/bengutas/"><img src="https://img.shields.io/badge/Live_Specimen-GitHub_Pages-brightgreen.svg" alt="Online Specimen"></a>
  <a href="#installation-and-web-integration"><img src="https://img.shields.io/badge/Formats-TTF_|_OTF_|_WOFF_|_WOFF2-blue.svg" alt="Formats"></a>
  <a href="#dual-family-typeface-architecture"><img src="https://img.shields.io/badge/Version-v3.0.0_(Bengü_Stela_Edition)-orange.svg" alt="Version v3.0.0"></a>
</p>

**Bengü Taş** (*Bengutas*) is an open-source, dual-family typographic system inspired by the 8th-century epigraphic stone inscriptions of the Orkhon Valley (*Kül Tigin*, *Bilge Khagan*, and *Tonyukuk* stelae). Re-engineered in **V3.0 ("Bengü Stela")**, it pairs **~1.45:1 archaic iron-chisel trench contrast** and **taut bowed-stone composite-bow (*yay*) facets** with protruding Orkhon spear-stems, `4°`-pitched arms, tall stele proportions, and OpenType kerning across both families.

> *Öd Teŋri yasar, kisi ogli qop ölgeli törümis.*  
> *"Time is ordained by Heaven; mortal man is born only to pass away."*  
> — **Kül Tigin Stela (AD 732)**

---

## 🏛️ Live Specimen & Interactive Type Studio

An interactive type specimen with live font switching, variable size/tracking/leading controls, Orkhon epigraphic anatomy cards, and a 157-glyph inspector is available at:  
👉 **[https://enisn.github.io/bengutas/](https://enisn.github.io/bengutas/)**

---

## 📐 Dual-Family Typeface Architecture

Bengutas is built as a complementary two-part system engineered for high-contrast display titles and sustained editorial reading:

| Family | Classification | Intended Use | Distinctive V3 Traits |
| :--- | :--- | :--- | :--- |
| **Bengutas Display** | Epigraphic Lapidary | Titles, Headers, Posters, Game UI Badges, Brand Identity | **~1.45:1 iron-chisel trench contrast** (~100–102 UPM walls vs. ~68–72 UPM arches/bars), taut bowed-stone facets with sculpted chisel stops (`O, Q, C, G, U, S`), tall archaic stele stance, protruding Orkhon spear-stems (`+28–32 UPM`), disciplined `4°` rising Orkhon arms (`E, F, L, H`), yurt-peak `A`, diamond-chisel punctuation, optical petite small-caps (`a–z`) with Turkish-aware `locl`, and 766 OpenType kerning pairs. |
| **Bengutas Sans** | Lapidary Grotesque | Body Copy, UI, Editorial, Lore Descriptions | Unified 36°–38° chisel stem heads (`A–Z, a–z`), 22–28 UPM acute V-notch ink-traps at stem junctions (`B, D, E, F, H, L, M, N, P, R`), taut *yay* bowed kick-legs (`K, R, k`), 45° diamond-chisel dots (`i, j, İ, Ö, Ü, ö, ü, : ; . ! ?`), angled chisel breves (`Ğ, ğ`), flat baselines (`y=800`), and 221 OpenType kerning pairs. |

---

## 🏹 Orkhon Epigraphic Research & V3 Design System

### From Wood-Rune Polygons (V1) & Monoline Notches (V2) to Bengü Stela (V3)

1. **The Germanic Wood-Grain Trap (V1):** Early Germanic runes (*Elder Futhark*) were carved into wooden staves with horizontal grain, forcing strictly straight polygonal segments. Forcing `curves=False` onto rounded Latin letters in V1 produced a Germanic wood-rune look rather than Central Asian stone epigraphy.
2. **The Monoline & Decorative-Notch Lesson (V2):** V2 introduced Orkhon *yay* curves, but stayed nearly monoline (`~1.04:1`) with single-segment quadratic `Q` ovals (`O` forming a blunt `146.6°` Gothic almond) and repeated deep V-notches (`B, D, P, R, E`) that clashed visually with smooth bowed lobes.
3. **Bengü Stela — Archaic Steppe Stone Synthesis (V3):** The 8th-century Orkhon stelae (*Kül Tigin* AD 732, *Bilge Khagan* AD 735, *Tonyukuk* c. AD 716) unite **uncompromising granite severity** with **living steppe monumentality**. Avoiding both glossy Roman brush contrast (`2.15:1`) and clumsy wood-rune polygons, V3 carves letters with **~1.45:1 iron-chisel trench contrast**, **taut bowed-stone facets** meeting at crisp chisel-stop turns, **protruding spear-stems**, and **`4°` rising Orkhon arms**.

### Six Morphological Patterns of Bengutas Display V3

| # | Morphological Pattern | Orkhon Stela Precedents | V3 Latin Glyph Implementation |
| :--- | :--- | :--- | :--- |
| **1** | **Taut Bowed-Stone Facets & Chisel Stops** | `𐰖` (*y¹*), `𐱃` (*t¹*), `𐰣` (*n¹*), `𐰏` (*g²*) | `O, Q, C, G, U, 0` are carved with 8 taut bowed cubic facets meeting at sculpted chisel-stop shoulders (`~100–102 UPM` walls, `~68–72 UPM` vaults)—neither smooth Roman ovals nor flat CAD octagons. |
| **2** | **Protruding Spear-Stems & Unified Bowls** | `𐰉` (*b¹*), `𐰘` (*y²*), `𐰽` (*s¹*) | Vertical stele spines (`B, D, E, F, K, L, N, P, R`) rise **`+28–32 UPM`** as proud chiseled spear-crowns above branch/bowl joins, while bowls emerge cleanly behind the shoulder without V2's hard-notch clash. |
| **3** | **Disciplined `4°` Rising Orkhon Arms** | `𐰀` (*a*), `𐰃` (*i*), `𐰦` (*nt*) | Linear horizontal bars (`E, F, L`) and the bridge of `H` avoid sterile `0°` CAD horizontals, rising subtly by **`4°–5°`** in the gesture of Orkhon stone strokes, while `A` keeps its yurt-peak crossbar (`𐰉`). |
| **4** | **Tall Stele Stance & *Tamga* Diagonals** | Monumental stelae shafts, `𐰚` (*k²*), `𐰔` (*z*) | Narrower, prouder vertical proportions (`y=58..816`) unite heavy stone downstrokes (`~98–102 UPM`) with firm upstrokes (`~72–80 UPM`) across `A, K, M, N, V, W, X, Y, Z`. |
| **5** | **Diamond-Chisel Word Dividers** | `⁚` (Orkhon word separator) | All punctuation dots (`. , : ; ! ? … · •`) and Turkish diacritic dots (`İ, Ö, Ü, i.loclTRK, ö, ü`) are sculpted as 45° diamond chisel strikes, paired with yurt-roof circumflexes (`Â, Î, Û`) and *yay* V-breves (`Ğ, ğ`). |
| **6** | **Optical Petite Small-Caps, `locl` & `kern`** | Monumental majuscule cadence | Lowercase `a–z` renders as optically widened petite majuscules (`86%` width, `80.5%` height, `+6 UPM` stroke compensation) with Turkish `locl` (`i.loclTRK`), backed by **766 OpenType kerning pairs** (`GPOS` + legacy `kern`). |

### How Bengutas Sans Preserves Body-Copy Readability with Orkhon DNA

While **Bengutas Display V3** is built for monumental headlines, **Bengutas Sans** translates the same Orkhon chisel and *yay* vocabulary into a clean grotesque engineered for long-form editorial copy and 12px–16px UI labels:

1. **Unified 36°–38° Chisel Stem Heads:** Every vertical stem across uppercase (`B, D, E, F, H, I, J, K, L, M, N, P, R, U`) and lowercase ascenders/stems (`b, d, h, k, l, i, j, m, n, p, q, r, u, ı`) shares a consistent lapidary chisel bevel at its top entry while landing on a **100% flat `y=800` baseline** so the eye tracks effortlessly across lines of text.
2. **22–28 UPM Acute V-Notch Ink-Traps:** Where horizontal arms, bowls, or diagonals meet a vertical stem (`B, D, E, F, H, L, M, N, P, R, T, b, d, h, m, n, p, r`), a subtle 22–28 UPM acute V-notch echoes the Orkhon chisel groove while functioning as an optical **typographic ink-trap** that prevents dark pixel/ink clumping at small point sizes.
3. **Taut *Yay* Kick-Legs & Restrained Micro-Barbs:** `K`, `R`, and `k` feature taut composite-bow (*yay*) kick-legs, while linear arms (`E, F, G, L, T, Z, z, 2, 5, 7`) carry restrained 14–18 UPM Orkhon micro-barbs that never drop below the baseline.
4. **45° Diamond-Chisel Dots (`⁚`), Angled Breves & Kerning:** Dots on `i, j, İ, Ö, Ü, ö, ü` and punctuation use 45° lapidary diamond chisel strikes, paired with angled chisel-cut breves on `Ğ, ğ`, broken chevron cedillas on `Ç, Ş, ç, ş`, and **221 OpenType kerning pairs** (`GPOS` + `kern`) for smooth editorial rhythm.

---

## 🗿 Historical Context & Etymology of "Bengü Taş"

In Old Turkic, the phrase is inscribed in the Orkhon script as **𐰋𐰭𐰇 𐱃𐱁** (*beŋü taş* or *meŋgü taş*):
* **Bengü / Meŋü:** *Eternal, everlasting, immortal, perpetual.*
* **Taş:** *Stone, rock, monument.*
* **Literal Translation:** **"The Eternal Stone"** or **"Monument of Eternity."**

### Eighth-Century Orkhon Monuments
During the Second Turkic Khaganate (c. AD 720–735), the Göktürks erected monumental stelae in the Orkhon Valley of modern-day Mongolia to commemorate **Bilge Khagan**, prince **Kül Tigin**, and grand counsellor **Tonyukuk**. In the inscriptions, the rulers explicitly called these monuments **Bengü Taş**:
> *« ...men bökelerig bengü taş toqıtdım... »*  
> *"I had an eternal stone carved so that the memory would not perish."*

Released under the **SIL Open Font License 1.1**, Bengutas carries that 1,300-year-old epigraphic tradition into an open digital artifact for historical strategy games, literature, cultural institutions, and display typography.

---

## 📂 Repository Structure

```
bengutas/
├── build.sh              # One-step compiler, packager, and local installer
├── dist/                 # Ready-to-use production binaries
│   ├── ttf/              # TrueType format (.ttf) — Display, Display TR, Sans (Regular & Bold)
│   ├── otf/              # OpenType format (.otf)
│   └── web/              # Web formats (.woff, .woff2)
├── docs/                 # Interactive specimen hosted via GitHub Pages
│   ├── banner.png        # V3 typographic hero banner
│   ├── bengutas-fonts.zip# Complete downloadable font bundle
│   └── index.html        # Live web studio, Orkhon research showcase & 157-glyph inspector
├── src/                  # Multi-SVG Source of Truth & FontForge compilation pipeline
│   ├── glyphs/
│   │   ├── display/      # 158 master SVG files (157 encoded + i.loclTRK)
│   │   └── sans/         # 157 master SVG files
│   ├── metrics.json      # Advance widths, vertical metrics, Bold deltas & small-cap weight rules
│   ├── kerning.json      # OpenType kerning pairs for Display (766) & Sans (221)
│   └── build.py          # Compiles Regular/Bold, OpenType locl/ccmp/kern tables & binaries
├── CHANGELOG.md          # Release history
├── LICENSE               # SIL Open Font License 1.1
└── README.md
```

---

## 📦 Installation and Web Integration

### Downloads
Each release is published on [GitHub Releases](https://github.com/enisn/bengutas/releases/latest) with a `bengutas-fonts-<version>.zip` bundle (TTF, OTF, WOFF, WOFF2) and individual TTF files. Version history is documented in [`CHANGELOG.md`](CHANGELOG.md).

### Desktop (macOS, Windows, Linux)
Download the `.ttf` or `.otf` files from the latest release (or directly from `dist/ttf/` or `dist/otf/`) and install them via your operating system's font manager.

### Web (`@font-face` CSS)
```css
@font-face {
  font-family: 'Bengutas Display';
  src: url('dist/web/BengutasDisplay-Regular.woff2') format('woff2');
  font-weight: 400;
  font-style: normal;
}

@font-face {
  font-family: 'Bengutas Sans';
  src: url('dist/web/BengutasSans-Regular.woff2') format('woff2');
  font-weight: 400;
  font-style: normal;
}

h1, h2, .headline {
  font-family: 'Bengutas Display', serif;
  letter-spacing: 1.5px;
}

body, p {
  font-family: 'Bengutas Sans', sans-serif;
}
```

### Turkish Small-Cap `i` in Bengutas Display
`Bengutas Display` renders lowercase as petite small-caps, and a small capital `I` carries no dot in Latin typography. The default `i` is therefore dotless; the diamond-dotted form lives in the glyph `i.loclTRK` and is automatically selected by the OpenType `locl` feature when text is tagged with a Turkic language (`TRK`, `AZE`, `CRT`, `KAZ`, `TAT`):

```html
<h1 lang="en">Village</h1>     <!-- VILLAGE -->
<h1 lang="tr">Bilge Kağan</h1> <!-- BİLGE KAĞAN -->
```

Browsers, Word, InDesign, and Affinity honor the `lang` attribute automatically. For engines that do not process OpenType `locl` (such as Unity TextMeshPro), use the **Bengutas Display TR** build (`BengutasDisplayTR-*.ttf`), which sets the dotted petite-cap `i` as the default glyph for Turkish locales.

---

## 🛠️ Building Fonts from Source (Multi-SVG + JSON)

Individual `1000×1000` `viewBox` SVG files in `src/glyphs/` paired with `src/metrics.json` and `src/kerning.json` serve as the **Source of Truth** for all 158 Display and 157 Sans master glyphs.

### Editable Per-Glyph SVG Masters
Each glyph lives in its own vector file (for example `src/glyphs/display/U+0041_A.svg` or `src/glyphs/display/i.loclTRK.svg`) so individual letters can be edited directly in Inkscape, Illustrator, or Figma and tracked cleanly in Git diffs:
1. **`src/glyphs/display/`**: V3 *"Bengü Stela"* archaic Orkhon stone master glyphs (`A–Z`, `a–z` petite small-caps, 18 Turkish diacritics, numerals `0–9`, 77 epigraphic symbols, and `i.loclTRK`).
2. **`src/glyphs/sans/`**: Lapidary grotesque master glyphs with double-chisel terminals, ink-traps, and grounded flat baselines.

### Compiling Production Binaries
To compile all 6 font binaries (`Display Regular/Bold`, `Display TR Regular/Bold`, `Sans Regular/Bold`) in `.ttf`, `.otf`, `.woff`, and `.woff2` formats:

```bash
# Requires FontForge (sudo apt install fontforge)
./build.sh
```

The build pipeline (`src/build.py`):
1. Imports all SVG outlines directly from `src/glyphs/display/` and `src/glyphs/sans/` alongside advance widths and weight rules from `src/metrics.json`.
2. Normalizes contour directions, resolves overlaps with coordinate rounding, applies petite small-cap stroke compensation (`+6 UPM`), and expands Bold weights (`+24 UPM` for Display, `+32 UPM` for Sans) with degenerate-contour filtering.
3. Compiles OpenType `locl`, `ccmp`, and `kern` (`GPOS` + legacy `kern`) tables from `src/kerning.json`.
4. Updates `dist/`, `docs/`, and packages `docs/bengutas-fonts.zip`.

---

## 📜 License

This font software is licensed under the **SIL Open Font License, Version 1.1 (OFL 1.1)**.  
Reserved Font Names: `Bengü Taş`, `Bengutas`.

* **Permitted:** Free to use in commercial and personal projects, applications, websites, games, printed publications, and brand identities without royalties.
* **Prohibited:** Neither the font software nor any of its components may be sold by itself, or repackaged and sold under a different name.

---

**Bengü Taş (Bengutas)** — Epigraphic Lapidary Typeface Project.
