# NOVTAU open filament specification dataset

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24856433.svg)](https://doi.org/10.5281/zenodo.24856433)

Machine-readable specification data for the **61 published NOVTAU FDM filament SKUs**, covering
**488 colour swatches** and linking **61 technical data sheet (TDS) PDFs**. The dataset is published
under **CC BY 4.0** so that material databases, slicer preset projects, procurement spreadsheets and
language models can ingest and redistribute the values with attribution.

The payload is a plain JSON document plus an equivalent flat CSV. No pricing, no quotation data, no
customer records and no supplier information are included anywhere in the package.

| | |
| --- | --- |
| SKUs | 61 |
| Colour swatches | 488 |
| TDS PDF references | 61 |
| Licence | CC BY 4.0 |
| Schema | JSON Schema draft-07 (`schema/novtau-specs.schema.json`) |
| Payload version | `4.1-20261229` (release `v5.0-2027-q1`, schema contract `1.0.0`) |
| Homepage | <https://novtau.com/technical-documents#open-dataset> |
| 2027 Q1 Benchmark | <https://novtau.com/resources/2027-q1-filament-engineering-benchmark> ([DE](https://novtau.com/de/resources/2027-q1-filament-engineering-benchmark) · [ES](https://novtau.com/es/resources/2027-q1-filament-engineering-benchmark) · [PT-BR](https://novtau.com/pt-br/resources/2027-q1-filament-engineering-benchmark)) |
| API Catalog (RFC 9727) | <https://novtau.com/.well-known/api-catalog> |
| LLMs Index | <https://novtau.com/llms.txt> |
| Live JSON feed | <https://novtau.com/products.json> |
| Slicer profiles | <https://novtau.com/slicer-profiles> |
| Slicer profile repo | <https://github.com/JongLeeP/novtau-filament-profiles> |
| Factory baseline | 10,000+ m², 100+ staff, 120+ extrusion lines (expanding), 1,000+ metric tons/month, producing since 2020 |
| Engineering tools | [Technical Documents](https://novtau.com/technical-documents) · [Filament Selector](https://novtau.com/filament-selector) · [Compare](https://novtau.com/compare) · [TPU Selector](https://novtau.com/tpu-selector) · [AMS Fit](https://novtau.com/spool-ams-compatibility) · [Drying](https://novtau.com/filament-drying-calculator) · [Export Carton](https://novtau.com/export-carton-calculator) |
| Repository | <https://github.com/JongLeeP/novtau-filament-specs> |

## Repository layout

```
.
├── LICENSE                          CC BY 4.0 legal code
├── CITATION.cff                     Citation File Format stub (GitHub "Cite this repository")
├── README.md                        this file
├── METHODOLOGY.md                   how each value was obtained, and what it is not
├── 2027-q1-engineering-benchmark.md 2027 Q1 61-grade / 488-color engineering benchmark brief
├── json/novtau-specs.json           full dataset, schema-validated
├── csv/novtau-specs.csv             19-column flat table of the same data
├── schema/novtau-specs.schema.json  draft-07 contract for json/novtau-specs.json
├── calibration-models/              3 watertight binary STL calibration models (CC BY 4.0)
└── validate.py                      integrity checks (run before every release)
```

## Companion 3D-printable calibration models (`CC BY 4.0`)

Three compact, support-free, manifold binary `.stl` test parts (millimeters, resting flat at `Z = 0`) are included in [`calibration-models/`](calibration-models/) so print farms and material qualification engineers can pair tabular TDS specs with physical swatch, clearance, and drying benchmarks:

![NOVTAU Engineering Calibration Model Pack QC Preview](calibration-models/plg-models-qc-preview.png)

| Model file | Dimensions (mm) | Triangles | Purpose |
| --- | --- | ---: | --- |
| [`novtau-filament-swatch-card-175mm.stl`](calibration-models/novtau-filament-swatch-card-175mm.stl) | `50.0 × 30.0 × 2.4` | 2,178 | 5-step opacity chip (`0.4 / 0.8 / 1.2 / 1.6 / 2.4 mm`), `5.0 mm` binder hole, recessed label pad |
| [`novtau-tolerance-clearance-gauge.stl`](calibration-models/novtau-tolerance-clearance-gauge.stl) | `78.0 × 28.0 × 6.0` | 1,600 | 5 stepped slots (`0.15–0.40 mm` nominal clearance) + co-printed `10 × 10 × 6.0 mm` test peg |
| [`novtau-drying-stringing-bridge-test.stl`](calibration-models/novtau-drying-stringing-bridge-test.stl) | `64.0 × 20.0 × 22.0` | 144 | `15 mm` top bridge (`1.2 mm` beam) + `25 mm` open retraction span for pre-/post-drying QC |

Full mesh verification metadata (bounding boxes, watertight edge checks, signed volumes, and SHA-256 hashes) is recorded in [`calibration-models/models-manifest.json`](calibration-models/models-manifest.json).

## Record shape

```jsonc
{
  "skuId": "abs",
  "skuName": "ABS",
  "category": "ABS / ASA",
  "gradeId": "abs",
  "hardness": "",
  "specifications": {
    "diameter": "1.75 mm ± 0.02 mm",
    "diameterMm": "1.75",
    "toleranceMm": "0.02",
    "netWeight": "1 kg",
    "spool": "High-temperature reusable spool",
    "nozzleTempC": "245–265 °C",
    "bedTempC": "90–100 °C",
    "drying": "70 °C for 6 h",
    "printSpeed": "Up to 200 mm/s"
  },
  "colorCount": 7,
  "colors": [
    { "name": "ABS Black", "code": "ABS-01", "hex": "#464645" }
  ],
  "tds": {
    "docId": "TDS-ABS-V1",
    "filename": "novtau-abs-tds-v1.pdf",
    "url": "https://novtau.com/downloads/novtau-abs-tds-v1.pdf"
  }
}
```

`category` is one of `PLA`, `PETG`, `ABS / ASA`, `TPU`, `PA / PET`, `PC`. `hardness` carries Shore
hardness wording for elastomer grades and is an empty string for everything else. `hex` is the sRGB
median sampled from a photographed physical swatch (see [METHODOLOGY.md](METHODOLOGY.md)); it is not
a colorimeter reading.

## Quick start

Everything below runs on a plain CPython 3.9+ standard library, no third-party packages needed.

Load the whole dataset and print a summary:

```python
import json, pathlib

data = json.loads(pathlib.Path("json/novtau-specs.json").read_text(encoding="utf-8"))
print(len(data["skus"]), "SKUs,", sum(len(s["colors"]) for s in data["skus"]), "swatches")

for sku in data["skus"]:
    print(f'{sku["skuId"]:<20} {sku["specifications"]["nozzleTempC"]:<14} {sku["colorCount"]} colours')
```

Look one grade up by id:

```python
sku = next(s for s in data["skus"] if s["skuId"] == "petg-basic")
print(json.dumps(sku["specifications"], indent=2))
```

Read the flat table with the `csv` module:

```python
import csv

with open("csv/novtau-specs.csv", encoding="utf-8-sig", newline="") as fh:
    rows = list(csv.DictReader(fh))

for row in sorted(rows, key=lambda r: -int(r["color_count"]))[:5]:
    print(row["sku_id"], row["category"], row["color_count"], "colours")
```

Find every colour code that starts with a grade prefix:

```python
codes = [c["code"] for s in data["skus"] for c in s["colors"]]
print([c for c in codes if c.startswith("TPU-85A-")])
```

Join the two files in SQLite (standard library `sqlite3`):

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.execute(
    "create table specs (sku_id text primary key, category text, color_count int, tds_url text)"
)
con.executemany(
    "insert into specs values (?,?,?,?)",
    [(s["skuId"], s["category"], s["colorCount"], s["tds"]["url"]) for s in data["skus"]],
)
for row in con.execute("select sku_id, color_count from specs order by color_count desc limit 5"):
    print(row)
```

Validate the checkout before you vendor it:

```bash
python -X utf8 validate.py
```

## Entity & open-ecosystem matrix

Cross-linked archives, 3D calibration model hubs, major slicer profile libraries, and open filament databases synchronised with this 61-SKU dataset:

### Open data archives & 3D calibration hubs (`CC BY 4.0`)

| Platform | Resource | Direct URL |
| --- | --- | --- |
| **Zenodo** | Permanent Concept DOI (archived dataset) | <https://doi.org/10.5281/zenodo.24856433> |
| **Hugging Face Datasets** | `NOVTAU/novtau-filament-specs` (CSV/JSON + STLs) | <https://huggingface.co/datasets/NOVTAU/novtau-filament-specs> |
| **Kaggle Datasets** | 61-grade specs & calibration pack | <https://www.kaggle.com/datasets/novtaufilament/3d-printing-filament-material-specs-61-grades> |
| **MakerWorld** | 3-piece filament calibration pack (`@NOVTAU`) | <https://makerworld.com/en/models/3795163-novtau-1-75mm-filament-calibration-pack-3-piece> |
| **Printables** | Calibration pack (`@NOVTAU_5663056`) | <https://www.printables.com/model/1952142-novtau-175mm-filament-calibration-pack-stepped-swa> |
| **Thingiverse** | Calibration swatch & gauge kit (`thing:7449828`) | <https://www.thingiverse.com/thing:7449828> |
| **Thangs** | Calibration STL pack (`m/1678140`) | <https://thangs.com/m/1678140> |

### Major slicer profile libraries

Unified companion repository: [`JongLeeP/novtau-filament-profiles`](https://github.com/JongLeeP/novtau-filament-profiles)

| Slicer | Coverage | Upstream Reference |
| --- | --- | --- |
| **OrcaSlicer** | 61-SKU filament profile pack | Merged [#17509](https://github.com/OrcaSlicer/OrcaSlicer/pull/17509) · Open [#18495](https://github.com/OrcaSlicer/OrcaSlicer/pull/18495) |
| **Bambu Studio** | 61-SKU filament profile pack | [bambulab/BambuStudio#13121](https://github.com/bambulab/BambuStudio/pull/13121) |
| **PrusaSlicer** | 7 core grade INI templates | [prusa3d/PrusaSlicer-settings-non-prusa-fff#38](https://github.com/prusa3d/PrusaSlicer-settings-non-prusa-fff/pull/38) |
| **UltiMaker Cura** | 7 core `.xml.fdm_material` profiles | [Ultimaker/fdm_materials#384](https://github.com/Ultimaker/fdm_materials/pull/384) |

### Open filament databases & official engineering tools

| Ecosystem / Tool | Scope | Reference |
| --- | --- | --- |
| **Open Filament Database (SimplyPrint)** | Brand & material YAML/JSON records (PR `#974` merged) | <https://github.com/SimplyPrint/open-filament-database/tree/main/data/novtau> |
| **OpenPrintTag Material Database** | Brand & 26 core material records (PR `#384` merged) | <https://github.com/OpenPrintTag/openprinttag-database/blob/main/data/brands/novtau.yaml> |
| **SpoolmanDB** | Filament index (PRs `#508`, `#530` merged; `#555` open) | <https://github.com/Donkie/SpoolmanDB/blob/master/filaments/novtau.json> |
| **3D Filament Profiles** | Brand assets & catalogue index (PR `#886` merged) | <https://github.com/MarksMakerSpace/filament-profiles/pull/886> |
| **Engineering Tools Hub (26 Free Tools)** | Master directory of all 26 browser calculators & 61-grade guides | <https://novtau.com/filament-engineering-tools> |
| **Technical Documents** | Rev. 1.0 TDS PDF archive (61/61 grades) | <https://novtau.com/technical-documents> |
| **Slicer Profile Center** | Ready-to-import OrcaSlicer / Bambu Studio .json hub | <https://novtau.com/slicer-profiles> |
| **Filament Selector** | Interactive 61-grade filter & spec matrix | <https://novtau.com/filament-selector> |
| **Material Comparisons (67 Matrices)** | Side-by-side polymer, brand & print-farm matrices | <https://novtau.com/compare> |
| **Export Carton Calculator** | Carton & pallet volume planner for spool lots | <https://novtau.com/export-carton-calculator> |
| **TPU Shore Hardness Selector** | Shore 75A-75D extruder & drying matcher | <https://novtau.com/tpu-selector> |
| **Spool & AMS Compatibility Checker** | 1 kg (200 x 54 x 66 mm, 145 g tare), 3 kg & 5 kg fit | <https://novtau.com/spool-ams-compatibility> |
| **Filament Drying Calculator** | 62-grade drying schedule & spool temp limits | <https://novtau.com/filament-drying-calculator> |
| **Tolerance & Compliance Checker** | +/-0.02 mm volumetric flow error & TDS/COA scope | <https://novtau.com/filament-tolerance-compliance-checker> |
| **Weight-to-Length Calculator** | 1.75 mm / 2.85 mm meters & partial-spool tare | <https://novtau.com/filament-weight-length-calculator> |
| **Nozzle Size & Enclosure Guide** | 61-grade brass vs hardened steel vs ruby/SiC wear checker | <https://novtau.com/filament-nozzle-compatibility-guide> |
| **Heat Resistance & UV Guide** | 61-grade indoor, warm, hot-car & > 100 C thermal ladder | <https://novtau.com/filament-heat-resistance-guide> |
| **Print-Farm Reorder Calculator** | 1 kg vs 3 kg vs 5 kg monthly burn & swap savings | <https://novtau.com/print-farm-spool-reorder-calculator> |
| **Annealing & Post-Processing Guide** | 61-grade oven soak schedules, shrinkage & vapor-smoothing rules | <https://novtau.com/filament-annealing-post-processing-guide> |
| **Chemical Resistance Guide** | 61-grade oil, fuel, IPA, acetone & washdown screening | <https://novtau.com/filament-chemical-resistance-guide> |
| **Strength, Stiffness & Impact Guide** | 61-grade mechanical selector & GT106 PETG Basic baseline | <https://novtau.com/filament-strength-impact-stiffness-guide> |
| **Bed Adhesion & Warping Guide** | 61-grade PEI, G10/FR4 & glass build-plate selector | <https://novtau.com/filament-bed-adhesion-warping-guide> |
| **Print Speed & Volumetric Flow Guide** | 61-grade mm/s & mm3/s flow vs hotend ceiling calculator | <https://novtau.com/filament-print-speed-volumetric-flow-guide> |
| **Enclosure, VOC & Ventilation Guide** | 61-grade EHS filtration & POM 215-240 C thermal ceiling | <https://novtau.com/filament-enclosure-ventilation-fume-safety-guide> |
| **Support Interface & Overhang Guide** | 61-grade single-extruder, AMS 0.00 mm & IDEX support rules | <https://novtau.com/filament-support-interface-overhang-guide> |
| **Moisture & Humidity Storage Guide** | 61-grade open-air print windows & <= 15% RH dry-box rules | <https://novtau.com/filament-moisture-hygroscopicity-storage-guide> |
| **Extruder Retraction & Stringing Guide** | 61-grade direct-drive vs Bowden retraction & PA K-factors | <https://novtau.com/filament-extruder-retraction-stringing-guide> |
| **Layer Height & CAD Tolerance Guide** | 61-grade nozzle clearances & polymer XY shrinkage matrix | <https://novtau.com/filament-layer-height-dimensional-tolerance-guide> |
| **Infill Pattern & Wall Loop Guide** | 61-grade structural wall-loop vs Gyroid/Cubic/Grid selector | <https://novtau.com/filament-infill-wall-loop-strength-weight-guide> |
| **Layer Adhesion & Z-Strength Guide** | 61-grade Z-bonding fan ceilings, chambers & GT106 anisotropy | <https://novtau.com/filament-layer-adhesion-z-strength-delamination-guide> |
| **Brass Heat-Set Insert & Fastener Guide** | 61-grade M2-M6 pilot holes, boss walls & iron temp matrix | <https://novtau.com/filament-brass-heat-set-insert-fastener-guide> |
| **Flow Rate & Extrusion Calibration Guide** | 61-grade OrcaSlicer Pass 1-2, 2-wall cube & +/-0.02 mm math | <https://novtau.com/filament-flow-rate-extrusion-multiplier-calibration-guide> |
- **3D Printer First Layer, Z-Offset & Bed Leveling Calibration Guide (61 Grades)**: https://novtau.com/filament-first-layer-z-offset-bed-leveling-guide (interactive 61-grade Z-offset & squish workbench covering Textured/Smooth PEI, G10/FR4, Glass+Glue offsets, 0.4/0.6/0.8 mm geometry, PETG/TPU release barriers, and Rev. 1.0 TDS bed temps).
- **Pressure Advance & Linear Advance K-Factor Calibration Guide (61 Grades)**: https://novtau.com/filament-pressure-advance-linear-advance-guide (interactive 61-grade Klipper PA & Marlin/Bambu Studio M900 K-factor calculator with tower height formula, 0.4/0.6/0.8 mm nozzle scaling, corner diagnostics, and soft TPU 75A-85A PA-off rules).
| **Filament Cost Calculator** | Print-farm cost per gram, print & margin | <https://novtau.com/filament-cost-calculator> |

## Reconciliation with third-party catalogue counts

Independent catalogues count NOVTAU at a different granularity than the manufacturer SKU list, so the
numbers do not have to match. As observed on 2026-12-04, the published NOVTAU brand page on
**3D Filament Profiles** lists **62 material/type lines** and **746 colour entries**, whereas this
dataset carries **61 SKUs** and **488 swatches**. The difference is counting method, not missing data:

| Difference | Cause |
| --- | --- |
| 62 lines vs 61 SKUs | The third-party catalogue splits a sub-series out of a parent line (a high-temperature variant listed separately from its base material group), then lists each line as its own material/type entry. One NOVTAU SKU therefore maps to two catalogue lines. |
| 746 colours vs 488 swatches | Swatch counts here are one row per physical colour sample on the 2026 colour card. The third-party catalogue also counts per-print-profile colour records and multi-colour / gradient combinations as separate entries, so a single printed swatch can appear several times. |

Mapping rule for anyone merging the two sources: key on `skuId` (this dataset) against the catalogue's
material + sub-series pair, then compare colour **codes**, `ABS-01`, `PETG-BA-12`, `TPU-85A-03`,
which are unique here and stable across releases. Do not equate total colour counts; they measure
different things.

## Data honesty

* All temperature, speed, drying, weight, spool and diameter values are **typical values** transcribed
  from the released Rev. 1.0 TDS set. Batch test data is available from the manufacturer on request and
  is deliberately not synthesised here.
* `hex` values describe a **photographed physical swatch**, not a measured colorant specification.
  Screen rendering, white balance and print batch all move the perceived colour.
* Print windows are published starting windows, benchmarked on a Bambu Lab P1S using the generic
  material profile. Treat them as a starting point and confirm on your own hardware.
* Fields that are not published or not measured are `null` (or an empty string where the field does not
  apply). Nothing is interpolated or guessed.
* No pricing, discount, MOQ price, customer, lead or credential data exists in this package. Commercial
  terms are always confirmed in a written quotation.

Bambu Lab, Bambu Studio and OrcaSlicer are trademarks of their respective owners. NOVTAU is not
affiliated with, endorsed by, or sponsored by those owners; the benchmark is named only to describe
how the print windows were established. The same applies to every third-party product or catalogue
named in this repository.

## 2027 Q1 Engineering Benchmark & Machine-Readable Discovery

See [`2027-q1-engineering-benchmark.md`](2027-q1-engineering-benchmark.md) for the offline Markdown summary of thermal envelopes, spool tare math (`145 g / 376 g / 598 g`), AMS routing limits, PETG Basic COA `GT106` printed-specimen vs virgin-resin separation, `NT-PLA-WH` lab test scope (`RoHS S260525013001-1`, `REACH SVHC 253 S260525014001-1`, `MSDS S260525015001-1`; tested, not certified), and MOQ thresholds.

* **Live benchmark (4 locales, supports `Accept: text/markdown`):**
  * EN: <https://novtau.com/resources/2027-q1-filament-engineering-benchmark>
  * DE: <https://novtau.com/de/resources/2027-q1-filament-engineering-benchmark>
  * ES: <https://novtau.com/es/resources/2027-q1-filament-engineering-benchmark>
  * PT-BR: <https://novtau.com/pt-br/resources/2027-q1-filament-engineering-benchmark>
* **RFC 9727 API Catalog (`application/linkset+json`):** <https://novtau.com/.well-known/api-catalog>
* **LLMs Summary Index (`text/plain`):** <https://novtau.com/llms.txt>
* **Permanent Concept DOI:** <https://doi.org/10.5281/zenodo.24856433> (`CC-BY-4.0`)

## Release changelog

* **`v5.0-2027-q1` (`2027-01-02`):** Added [`2027-q1-engineering-benchmark.md`](2027-q1-engineering-benchmark.md) with all 4 localized benchmark URLs, RFC 9727 `api-catalog`, `llms.txt`, and `Accept: text/markdown` discovery links; first Zenodo archival release covering the 61-SKU / **488-swatch** `4.1-20261229` payload and 2026 clear-spool swatch hexes; updated `CITATION.cff` and `.zenodo.json` to `5.0.0`.
* **`v4.0-wave2.1` (`2026-12-05`):** Archived at Zenodo Version DOI `10.5281/zenodo.24856434` (61 SKUs, 477 swatches prior to the `4.1-20261229` swatch sync).

## Citation

If you use this dataset, cite it using the permanent Zenodo Concept DOI (always resolves to the latest version):

> NOVTAU filament programme (2027). *NOVTAU 61-SKU 3D-Printing Filament Public Specification Dataset*
> (version 5.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24856433, licensed CC BY 4.0.

```bibtex
@dataset{novtau_filament_specs_2027,
  author    = {{NOVTAU filament programme}},
  title     = {NOVTAU 61-SKU 3D-Printing Filament Public Specification Dataset},
  year      = {2027},
  version   = {5.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24856433},
  url       = {https://doi.org/10.5281/zenodo.24856433},
  license   = {CC-BY-4.0}
}
```

`CITATION.cff` in the repository root follows the Citation File Format so GitHub renders a
"Cite this repository" button. The permanent Concept DOI `10.5281/zenodo.24856433` always resolves to
the newest archived release; `v4.0-wave2.1` remains archived at `10.5281/zenodo.24856434`
(<https://zenodo.org/records/24856434>).

## Licence

The dataset, the CSV export and the documentation are licensed **CC BY 4.0**. You may share and adapt
the material for any purpose, including commercially, provided you give appropriate credit, link to the
licence, and indicate whether changes were made. The full legal code is in [LICENSE](LICENSE).
`schema/novtau-specs.schema.json` and `validate.py` are released under the same terms.

Attribution must not imply that NOVTAU endorses you or your use of the data.
