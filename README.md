# Bengü Taş (Bengutas)

<p align="center">
  <img src="docs/banner.png" alt="Bengü Taş Typeface Hero Banner" width="800">
</p>

<p align="center">
  <a href="https://opensource.org/licenses/OFL-1.1"><img src="https://img.shields.io/badge/License-OFL_1.1-amber.svg" alt="License: OFL-1.1"></a>
  <a href="https://enisn.github.io/bengutas/"><img src="https://img.shields.io/badge/Live_Specimen-GitHub_Pages-brightgreen.svg" alt="Online Specimen"></a>
  <a href="#installation-and-web-integration"><img src="https://img.shields.io/badge/Formats-TTF_|_OTF_|_WOFF_|_WOFF2-blue.svg" alt="Formats"></a>
  <a href="#dual-family-typeface-architecture"><img src="https://img.shields.io/badge/Version-v3.1.1_(Bengü_Stela_Edition)-orange.svg" alt="Version v3.1.1"></a>
</p>

**Bengü Taş** (*Bengutas*) is a pair of open-source Latin typefaces inspired by the eighth-century inscriptions of Kül Tigin, Bilge Khagan and Tonyukuk. V3, *Bengü Stela*, combines tall capitals, curved strokes, projecting stems and angled terminals. Both families include Turkish letters, Ŋ and ŋ for transliteration, and the two-dot word divider ⁚ (U+205A).

> *Öd Teŋri yasar, kisi ogli qop ölgeli törümis.*  
> *"Time is ordained by Heaven; mortal man is born only to pass away."*  
> — **Kül Tigin Stela (AD 732)**

---

## 🏛️ Live Specimen & Interactive Type Studio

The [published specimen](https://enisn.github.io/bengutas/) follows the deployed version. Open [the local specimen](docs/index.html) to try the current build, inspect its 160 visible characters and compare the cuts. In **Type Studio**, choose **Text Language** to switch between Türkçe and English without losing your text. On small screens, open **More** first.

---

## 📐 Dual-Family Typeface Architecture

Bengutas is built as a complementary two-part system engineered for high-contrast display titles and sustained editorial reading:

| Family | Classification | Intended Use | Distinctive V3 Traits |
| :--- | :--- | :--- | :--- |
| **Bengutas Display** | Epigraphic Lapidary | Titles, posters, badges and branding | Tall capitals, angled tips, rising arms, pointed curves and petite small caps with language-sensitive `i`. |
| **Bengutas Sans** | Lapidary Grotesque | Body copy, user interfaces and captions | Conventional lowercase, flat feet, angled stroke endings, small notches at joins and diamond dots. |

---

## 🏹 Orkhon Epigraphic Research & V3 Design System

### From V1 polygons to V3 curves

**V1** used straight segments even for round letters. Repeated angular outlines sometimes suggested Germanic runes. [Unicode §14.8](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-14/) describes a visual resemblance between the scripts. Angles alone tell us little about which writing tradition or material a viewer will recognize.

**V2** introduced bow-shaped curves and deep notches. The transition from the straight stems to the rounded bowls was especially visible in B and D.

**V3** gives the stems more weight and lets them project above the joins. Compare the combination of straight stems, branches and curved marks on the [Kül Tigin monument](https://commons.wikimedia.org/wiki/File:Kultigin_Monument_of_Orkhon_Inscriptions.jpeg). The angles and ratios below describe the Latin drawings. The Old Turkic characters in this document and the specimen use a separate system font.

### Six Morphological Patterns of Bengutas Display V3

| # | Design detail | Visual reference | V3 Latin drawing |
| :--- | :--- | :--- | :--- |
| **1** | **Bowed curves** | 𐰖, 𐱃, 𐰣, 𐰏 | The curves of O meet at points at the top and bottom. Its Regular sides are roughly 1.45 times as thick as the arches. |
| **2** | **Projecting stems** | 𐰉, 𐰘, 𐰽 | In B, D, P and R the upright extends beyond the bowl. |
| **3** | **Rising arms** | 𐰀, 𐰃, 𐰦 | The slopes of E, F, L and H vary. The H crossbar rises 44 units over 256, about 9.8° between its ends. |
| **4** | **Diagonals** | 𐰚, 𐰔 | A, K, M, N and V pair a heavier downstroke with a lighter return stroke. |
| **5** | **Word division** | ⁚ | Two diamonds form U+205A. It has its own outline and spacing, separate from the colon. |
| **6** | **Petite small caps** | Capital rhythm | Lowercase forms are shorter, with additional stroke weight. In Turkish the small cap i has a diamond dot. |

### Bengutas Sans

Sans carries the angled stem ends and diamond dots into a conventional lowercase alphabet. Flat feet give letters like H, I, i and n a common baseline. Small cuts at the joins of B, D and R keep those corners open. Set a line such as `ATTİLA ⁚ Bilge Kağan ⁚ Teŋri` in both weights to compare spacing and accents.

---

## 🗿 Historical Context & Etymology of "Bengü Taş"

The name means “eternal stone.” Bengutas interprets the visual rhythm of the inscriptions in Latin letters. In the sample *Teŋri ⁚ Bengü Taş*, ŋ is a Latin letter and ⁚ represents the two-dot separator found in the inscriptions. For the script and its punctuation, see the [Unicode description of Old Turkic](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-14/).

---

## 📂 Repository Structure

```
bengutas/
├── build.sh              # Compiler and packager with optional install and sync
├── sync.sh               # Explicit copy to sibling projects
├── dist/                 # Ready-to-use production binaries
│   ├── ttf/              # TrueType format (.ttf) — Display, Display TR, Sans (Regular & Bold)
│   ├── otf/              # OpenType format (.otf)
│   └── web/              # Web formats (.woff, .woff2)
├── docs/                 # Interactive specimen hosted via GitHub Pages
│   ├── banner.png        # V3 typographic hero banner
│   ├── bengutas-fonts.zip# Complete downloadable font bundle
│   └── index.html        # Live web studio, Orkhon research showcase & 160-character inspector
├── src/                  # Multi-SVG Source of Truth & FontForge compilation pipeline
│   ├── glyphs/
│   │   ├── display/      # 161 master SVG files (160 encoded + i.loclTRK)
│   │   └── sans/         # 160 master SVG files
│   ├── metrics.json      # Advance widths, vertical metrics, Bold deltas & small-cap weight rules
│   ├── kerning.json      # OpenType kerning pairs for Display and Sans
│   └── build.py          # Compiles Regular/Bold, OpenType locl/ccmp/kern tables & binaries
├── tests/                # Checks for binaries, shaping, contours and downloads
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
`Bengutas Display` uses petite small caps for lowercase letters. Its default `i` is dotless. The OpenType `locl` feature selects the diamond-dotted form `i.loclTRK` for `TRK`, `AZE`, `CRT`, `KAZ` and `TAT`.

```html
<h1 lang="en">Village</h1>     <!-- VILLAGE -->
<h1 lang="tr">Bilge Kağan</h1> <!-- BİLGE KAĞAN -->
```

Use `lang="tr"` for Turkish text in a browser. For engines that ignore OpenType `locl`, use **Bengutas Display TR** (`BengutasDisplayTR-*.ttf`). That variant always uses a dotted lowercase `i`. The dotless `ı` stays distinct in both variants. Test text with `Bilge ılık I İ i ı`.

---

## 🛠️ Building Fonts from Source (Multi-SVG + JSON)

The masters in `src/glyphs/` are editable SVGs with a 1000 × 1000 viewBox. Display has 160 encoded drawings and the `i.loclTRK` alternate. Sans has 160 drawings. The compiler also supplies space, non-breaking space and a zero-width combining dot for decomposed dotted i.

### Building and packaging

Run `./build.sh` with Bash, FontForge with Python and WOFF2 support, and Info-ZIP. It builds Display, Display TR and Sans in Regular and Bold, each as TTF, OTF, WOFF and WOFF2. The script updates `dist/`, the TTF and WOFF2 copies in `docs/` and the 24-file archive `docs/bengutas-fonts.zip`. It leaves other projects, your desktop and installed fonts alone.

- `./build.sh --install` also installs the six TTFs under the current user's font directory and runs `fc-cache`.
- `./build.sh --sync` also copies the TTFs to `../SteppeKings/Assets/UI/Fonts/` and web fonts to `../SteppeKingsWeb/public/fonts/`. Both destinations must exist. Use `./sync.sh` to copy an existing build.

### Spacing and shaping

`src/metrics.json` supplies the advance and an optional `x_offset` for positioning the outline. The compiler centers the weight expansion, then applies the final advance. Bold adds 26 units in Display and 30 in Sans by default, with separate space widths. Display A advances 575 units in Regular and 601 in Bold.

Individual glyphs can override the family increment with `bold_advance_delta` and replace `x_offset` with `bold_x_offset` before centering. These overrides preserve the 3.1.0 Bold widths when restoring narrower Regular advances. Pair-specific adjustments live in `src/kerning.json`.

`src/kerning.json` supplies the GPOS pairs. TTF files also include legacy kerning for encoded glyphs. The unencoded Turkish alternate in Display uses GPOS. OpenType `ccmp` prevents duplicate dots on decomposed i.

### Checking the build

The Python tests require FontTools with WOFF support and Pillow with RAQM. The second command uses FontForge to look for open contours, self-intersections and incorrect winding in the generated files.

```bash
python3 -m unittest discover -s tests -v
fontforge -lang=py -script tests/validate_outlines.py
```

---

## 📜 License

This font software is licensed under the **SIL Open Font License, Version 1.1 (OFL 1.1)**.  
Reserved Font Names: `Bengü Taş`, `Bengutas`.

* **Permitted:** Free to use in commercial and personal projects, applications, websites, games, printed publications, and brand identities without royalties.
* **Prohibited:** Neither the font software nor any of its components may be sold by itself, or repackaged and sold under a different name.

---

**Bengü Taş (Bengutas)** — Epigraphic Lapidary Typeface Project.
