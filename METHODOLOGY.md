# Methodology

This document states exactly where every value in `json/novtau-specs.json` comes from, what it is, and
what it is **not**. It exists so that a downstream catalogue, a slicer preset maintainer or a language
model can attribute a number correctly instead of guessing.

Payload version `4.0-wave2`, schema contract `1.0.0`, exported 2026-12-05.

## 1. What is in the dataset

One record per **published NOVTAU filament SKU** — 61 records. Per record:

| Field group | Fields | Nature |
| --- | --- | --- |
| Identity | `skuId`, `skuName`, `category`, `gradeId`, `hardness` | Catalogue naming as published on the product pages |
| Process window | `nozzleTempC`, `bedTempC`, `drying`, `printSpeed` | Typical values transcribed from the released Rev. 1.0 TDS set |
| Geometry / packaging | `diameter`, `diameterMm`, `toleranceMm`, `netWeight`, `spool` | Nominal + verified tolerance, net filament mass, spool type |
| Colour | `colors[].name`, `colors[].code`, `colors[].hex` | Published colour names and codes; `hex` sampled from the photographed physical 2026 colour card |
| Documents | `tds.docId`, `tds.filename`, `tds.url` | Pointer to the public technical data sheet PDF for that grade |

## 2. Sources, one by one

### 2.1 Process window — TDS typical values

The nozzle temperature, bed temperature, drying schedule and print speed ranges are the **published
starting windows** from the released Rev. 1.0 technical data sheet for each grade. They are transcribed,
not re-measured. Where a grade publishes a single value rather than a range, the value is copied
verbatim; the punctuation style (for example `245–265 °C` in one record and `250 - 275 °C` in another)
is preserved from the source document rather than normalised, so that a buyer can trace a value back to
its sheet.

Print windows were established **on a Bambu Lab P1S using the manufacturer's generic material profile**,
which is why several records read as a speed ceiling ("Up to 200 mm/s") rather than a tested maximum.
These are the same starting points a customer would type into a stock generic profile. They are a
baseline, not a claim about the maximum achievable throughput on tuned hardware.

`printSpeed` is therefore a published ceiling on the reference machine. It is not a volumetric flow
limit and it is not a claim of print quality at that speed.

### 2.2 Colour — photographed physical swatch, sRGB median

Every `hex` value comes from the **physical 2026 printed colour card**:

1. Each printed swatch is photographed under fixed studio lighting.
2. The centre region of each swatch image is sampled and the **median sRGB value** of that region is
   recorded as `#rrggbb`.

This procedure produces a consistent, comparable, reproducible starting colour for a software swatch.
**It is not colorimetry.** No colorimeter or spectrophotometer was used, no CIELAB/D50 measurement was
taken, and no ΔE value is published or implied. Anyone who needs a measured colorant specification
should request a physical sample or a batch colour report from the manufacturer.

Consequences worth stating plainly:

* The hex value describes *a photograph of a printed swatch*, so print batch, filament moisture, nozzle
  wear and photo white balance all shift it.
* Screen rendering differs between displays; the same hex will look different on a wide-gamut monitor
  and a laptop panel.
* A hex value is not a colour code. Use `colors[].code` (`ABS-01`, `PETG-BA-12`, `TPU-85A-03`, …) as the
  stable key when joining to another catalogue; the hex may be re-sampled in a later version without the
  colour itself changing.

The colour set itself is the published colour offering per grade, so `colorCount` and the length of
`colors` describe the current colour card, not an inventory quantity.

### 2.3 Diameter and tolerance — in-line laser gauge

`1.75 mm` nominal with `±0.02 mm`, verified **in-line by a laser diameter gauge during extrusion**. The
tolerance figure is the production control band, not a laboratory round-robin measurement. `diameterMm`
and `toleranceMm` are the numeric form of the same two numbers for machine use.

### 2.4 Spool and packaging

`netWeight` is the nominal net filament mass per spool (`1 kg`). `spool` names the carrier type. The
reference spool geometry used across the published range is **200 × 54 × 66 mm** with a **145 g** empty
spool weight; that geometry is what the print-profile projects and database entries are aligned to.

### 2.5 Documents

`tds.url` points at the public PDF for that grade on `novtau.com`. All 61 URLs resolve to distinct PDF
files. `tds.docId` is the document revision identifier (`TDS-<GRADE>-V1`), which lets a consumer detect
when a sheet is superseded.

## 3. Null and empty policy

* A field that is **not published and not measured** is written as `null`. It is never interpolated,
  averaged, or copied from a neighbouring grade.
* `hardness` is an empty string for the 52 non-elastomer grades, because Shore hardness does not apply
  to them. The 9 elastomer grades carry the published Shore wording (`Shore 85A`, `Shore 95A`, `Shore 72D`, …).
* In this release all 61 records carry all nine process/geometry fields and all TDS pointers. There are
  zero `null` hex values; if a future colour is published without a swatch photograph, its `hex` will be
  `null` rather than a guess.

## 4. What is deliberately excluded

| Excluded | Reason |
| --- | --- |
| Prices, discounts, MOQ pricing, quotation terms | Commercial terms are per-quotation; the public dataset carries no price data at all |
| Customer, lead, contact or account data | Not public, and never belongs in an open dataset |
| Supplier, resin and granule information | Confidential upstream detail; disclosure would breach supplier agreements |
| Batch test reports and mechanical test curves | Available from the manufacturer on request; publishing a subset would invite misreading |
| Any measured colorimetry (CIELAB, ΔE, spectrophotometer) | Not performed. See §2.2 |

`validate.py` enforces the zero-price and zero-confidentiality rules mechanically: it fails the build if
a price/cost/quotation key, a currency amount, a contact/credential key, or a private-directory path
appears anywhere in the shipped files.

## 5. Reconciliation note: 61 SKUs / 477 swatches vs 62 lines / 746 colours

Third-party catalogues count at a different granularity. The NOVTAU brand page on 3D Filament Profiles
lists 62 material/type lines and 746 colour entries; this dataset has 61 SKUs and 477 swatches. Both are
correct for what they measure:

* **62 vs 61** — the catalogue promotes one sub-series of a parent material group to its own
  material/type line, so one manufacturer SKU appears as two catalogue lines.
* **746 vs 477** — the catalogue also counts per-print-profile colour records and multi-colour/gradient
  combinations, so one printed swatch can be counted several times.

The stable join key is `skuId` here against the catalogue's material + sub-series pair, then colour
**codes**. Totals should not be equated.

## 6. Reproducibility and versioning

* `generatedAt` records the timestamp of the export that produced the file.
* `datasetVersion` changes whenever any value changes; `schemaVersion` changes only when the JSON contract
  changes.
* `validate.py` is the release gate. It checks file presence, JSON/CFF/schema parsing, schema conformance,
  `skuCount == len(skus) == 61`, CSV↔JSON field-by-field agreement, unique colour codes, 477 swatches,
  https-only `novtau.com` URLs, `.pdf` TDS targets, and the zero-price / zero-PII / zero-laboratory-claim
  assertions.

Corrections are welcome: open an issue with the `skuId`, the field, the published source and the correct
value. A correction that cannot be pointed at a public NOVTAU document will not be merged.

## 7. Trademarks

Bambu Lab, Bambu Studio and OrcaSlicer are trademarks of their respective owners; 3D Filament Profiles
is a third-party catalogue. They are named here only to describe the reference machine and the counting
methodology. NOVTAU is not affiliated with, endorsed by, or certified by any of them.
