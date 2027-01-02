# 2027 Q1 Print Farm Filament Engineering Benchmark Brief

- **Dataset Release:** `v5.0-2027-q1` (`2027-01-02`, payload `4.1-20261229`, schema `1.0.0`)
- **Permanent Concept DOI:** <https://doi.org/10.5281/zenodo.24856433> (`10.5281/zenodo.24856433`)
- **License:** `CC-BY-4.0` (<https://creativecommons.org/licenses/by/4.0/>)
- **Live Edition:** 2027 Q1 Edition | Rev. 1.0 Catalog Grounding (published `2027-01-01`)

## Canonical Live Benchmark URLs (4 Locales)

All four localized benchmark pages support HTTP content negotiation with `Accept: text/markdown` in addition to HTML rendering:

| Locale | Canonical URL |
| --- | --- |
| English (EN) | <https://novtau.com/resources/2027-q1-filament-engineering-benchmark> |
| German (DE) | <https://novtau.com/de/resources/2027-q1-filament-engineering-benchmark> |
| Spanish (ES) | <https://novtau.com/es/resources/2027-q1-filament-engineering-benchmark> |
| Portuguese (PT-BR) | <https://novtau.com/pt-br/resources/2027-q1-filament-engineering-benchmark> |

## Machine-Readable Discovery Endpoints

- **RFC 9727 API Catalog (`application/linkset+json`):** <https://novtau.com/.well-known/api-catalog>
- **LLMs Summary Index (`text/plain`):** <https://novtau.com/llms.txt>
- **Product Catalog Feed (`application/json`):** <https://novtau.com/products.json>
- **Full Spec Dataset (JSON / CSV):** <https://novtau.com/downloads/novtau-specs.json> | <https://novtau.com/downloads/novtau-specs.csv>
- **Content Negotiation:** Send `Accept: text/markdown` to any canonical benchmark URL above to receive structured Markdown directly.

> This benchmark brief summarizes verified catalog parameters across **61 published NOVTAU FDM filament grades** (**62 grade-variant spec rows**, **488 stock colors** across **6 active polymer families**), Rev. 1.0 thermal schedules, verified spool tare weights (`145 g / 376 g / 598 g`), standard PETG Basic COA `GT106` measurements, `NT-PLA-WH` lab test scope, and wholesale/OEM MOQ thresholds. Typical values only; no pricing, quotation terms, or customer records are included.

## Executive Snapshot

- **Published Catalog Grades:** 61 grades (62 grade-variant spec rows, 488 stock colors)
- **Diameter Tolerance:** `1.75 mm +/-0.02 mm` (in-line laser gauging)
- **Overall Thermal Envelope:** `190-300 °C` nozzle | `25-120 °C` bed | `50-100 °C` drying
- **Hardware Flags (Slicer Library):** 16 hardened-nozzle grades, 16 enclosed-chamber grades, 9 direct-drive external-only TPU grades
- **Factory Baseline:** 10,000+ m², 100+ staff, 120+ extrusion lines (expanding), 1,000+ tonnes/month, producing since 2020, 3,000+ customers worldwide
- **Verification & Inquiries:** Factory audits and live video factory tours available on request; paid samples credited toward the first bulk order; reply within 4 business hours

## 1. Portfolio & Polymer Family Thermal Envelope

Computed directly from the 61-SKU dataset (`json/novtau-specs.json`, payload `4.1-20261229`) and the companion slicer hardware library (`slicer-profiles.ts`). Values are **Typical values** for process planning; pair with the corresponding Rev. 1.0 TDS PDF before unattended fleet deployment.

| Polymer Family | Grades | Stock Colors | Nozzle Range | Bed Range | Print Speed | Drying Target | Hardened / Enclosed / DD-Only | Compliance Scope |
| --- | ---: | ---: | --- | --- | --- | --- | --- | --- |
| PLA | 21 | 202 | 190-240 °C | 25-65 °C | 40-500 mm/s | 50-55 °C (4-12 h) | 5 / 0 / 0 | `NT-PLA-WH` tested ref. (RoHS, REACH SVHC 253, MSDS) |
| PETG | 11 | 118 | 230-275 °C | 60-95 °C | 40-220 mm/s | 60-70 °C (4-8 h) | 4 / 1 / 0 | PETG Basic COA `GT106` ref. only; other grades batch COA on request |
| ABS / ASA | 6 | 24 | 230-280 °C | 75-110 °C | 40-200 mm/s | 70-90 °C (4-8 h) | 4 / 6 / 0 | Grade SDS and batch COA on request |
| TPU | 14 | 99 | 200-250 °C | 25-65 °C | 15-120 mm/s | 55-70 °C (4-8 h) | 1 / 0 / 9 | Grade SDS and batch COA on request |
| PC | 2 | 4 | 250-280 °C | 90-110 °C | 40-200 mm/s | 75-80 °C (4-6 h) | 0 / 2 / 0 | Grade SDS and batch COA on request |
| PA / PET | 7 | 41 | 215-300 °C | 40-120 °C | 25-150 mm/s | 65-100 °C (4-10 h) | 2 / 7 / 0 | Grade SDS and batch COA on request |

Totals: **61 grades**, **488 stock colors**, **16 hardened-nozzle**, **16 enclosed-chamber**, **9 direct-drive external-only TPU**.

## 2. Print-Farm Spool Tare, Changeover Math & AMS Hardware Boundaries

Filament is supplied by net polymer weight. Verified master carton specs apply strictly to the `1 kg` export pack; `3 kg` and `5 kg` carton dimensions and gross weights are confirmed on written quotation.

| Spool Format | Net / Tare / Gross | Spool Geometry | Master Carton | Swaps per 100 kg | AMS / Bay Fit |
| --- | --- | --- | --- | --- | --- |
| 1 kg Net (Standard) | 1,000 g / 145 g / 1,145 g | 200 x 54 x 66 mm welded plastic spool (detachable customizable) | 10 spools/carton \| 35 x 24 x 43 cm \| 0.03612 m3 \| 13.5 kg gross | 100 (Baseline) | Direct fit for rigid non-abrasive grades |
| 3 kg Net (Bulk Farm) | 3,000 g / 376 g / 3,376 g | Exceeds 200 mm enclosed bays; exact outer dims confirmed on quote | Confirmed on written quote | 34 (66.7% theoretical reduction, ~33.3 reels / 100 kg) | External bearing stand required (do not respool to 1 kg) |
| 5 kg Net (Bulk Farm) | 5,000 g / 598 g / 5,598 g | Exceeds 200 mm enclosed bays; exact outer dims confirmed on quote | Confirmed on written quote | 20 (80.0% swap reduction, 20 reels / 100 kg) | External bearing stand required (do not respool to 1 kg) |

### Multi-Spool System & Material Routing Rules

| Feeder / Printer System | Envelope | 1 kg Rigid Spool | 3 kg / 5 kg Bulk | Soft TPU & CF/GF Rule |
| --- | --- | --- | --- | --- |
| Bambu Lab AMS / P1S / X1C (enclosed bottom-roller bay) | 197-202 mm OD x 50-68 mm width | Fits welded 1 kg plastic spool (200 x 54 x 66 mm, zero paper dust) | Bypass (external rear bearing holder) | Soft TPU 75A-90A and abrasive CF/GF must bypass internal feeder path |
| Bambu Lab A1 / AMS Lite (open rotary hub) | 53-58 mm hub bore (54 mm NOVTAU bore fits) | Fits welded 1 kg plastic spool directly | Bypass (exceeds 1 kg spindle load rating) | Route soft TPU overhead direct-drive; CF/GF external with hardened nozzle |
| Creality CFS (enclosed multi-spool bay) | 197-202 mm OD x 50-68 mm width | Fits welded 1 kg plastic spool (rim rings required for optional kraft spools) | Bypass (external heavy spool stand) | Keep soft TPU and CF/GF composites off internal PTFE/gear paths |
| QIDI Box (enclosed multi-spool bay) | 197-202 mm OD x 50-68 mm width | Fits welded 1 kg plastic spool; verify high-temp spool class above 70 °C | Bypass (external bearing rack + dry cabinet) | Bypass for soft TPU and abrasive CF/GF; hardened steel nozzle mandatory for CF/GF |
| External Bearing Holder / Dry Cabinet | Unrestricted OD and width | Full support including kraft cardboard and high-temp spools | Recommended for 3 kg (376 g tare) and 5 kg (598 g tare) lines | Required path for soft TPU (overhead short feed) and abrasive CF/GF |

## 3. PETG Anisotropy (COA GT106) & PLA Compliance Scope (NT-PLA-WH)

Printed FDM mechanical properties are strictly separated from injection-molded base resin references, and laboratory compliance reports are strictly isolated to the tested sample. Both mechanical tables below carry **Typical values** labels.

### 3A. Standard PETG Basic Printed Specimen Typical Values (Internal COA ref. GT106, 2025-09-30)

Scope: **Standard non-reinforced PETG Basic ONLY**. Explicitly excludes `PETG-HT` and `PETG-CF`.

| Property | Test Method | Range / Value | Mean (Typical values) | Engineering Note |
| --- | --- | --- | --- | --- |
| Tensile Strength (X-Y, flat) | GB/T 1040.4 (2 parallel specimens) | 40.5-41.5 MPa | 41.0 MPa (Typical values) | Standard non-reinforced PETG Basic printed specimen |
| Elongation at Break (X-Y) | GB/T 1040.4 | 12.7-15.2% | 14.0% (Typical values) | In-plane ductility; markedly higher than Z build direction |
| Tensile Strength (Z, interlayer) | GB/T 1040.4 (2 parallel specimens) | 22.7-23.5 MPa | 23.1 MPa (Typical values) | ~56.3% of X-Y tensile strength; design load paths along X-Y |
| Elongation at Break (Z) | GB/T 1040.4 | 1.9-2.0% | 1.9-2.0% (Typical values) | Interlayer strain ceiling; avoid brittle snap features in Z |
| Flexural Strength | GB/T 9341 | 60.5-61.0 MPa | 60.5-61.0 MPa (Typical values) | Internal Technical COA ref. GT106 (2025-09-30) |
| Charpy Notched Impact Strength | GB/T 1043.1 | 4.2 kJ/m2 | 4.2 kJ/m2 (Typical values) | Excludes PETG-HT and PETG-CF |

### 3B. Virgin PETG Base Resin ASTM Reference Values (Not Printed Part Guarantees)

| Property | Reference Method | Value | Label | Boundary Note |
| --- | --- | --- | --- | --- |
| Density | ASTM D792 (injection-molded resin ref.) | 1.27 g/cm3 | 1.27 g/cm3 (Typical values) | Virgin PETG base resin reference, not guaranteed printed part value |
| Water Absorption | ASTM D570 (injection-molded resin ref.) | 0.12-0.15% | 0.12-0.15% (Typical values) | Dry at 60-65 °C for 4-8 h prior to production runs |
| Heat Deflection Temp. (HDT @ 0.45 MPa) | ASTM D648 (injection-molded resin ref.) | 77 °C | 77 °C (Typical values) | Base resin thermal ceiling reference; printed deflection depends on infill/walls |

### 3C. PLA Compliance Testing Scope (Sample `NT-PLA-WH` ONLY)

Wording boundary: All three Soar Testing Certification (2026) reports represent lab test results on representative white PLA sample **`NT-PLA-WH`** (**tested, not certified**). Non-PLA polymer families do **not** inherit these reports.

| Standard / Regulation | Report Ref. | Sample Scope | Lab & Date | Result | PDF |
| --- | --- | --- | --- | --- | --- |
| EU RoHS 2011/65/EU + (EU)2015/863 | `S260525013001-1` | Tested PLA sample `NT-PLA-WH` ONLY (non-PLA families excluded) | Soar Testing Certification, 2026 (28 May 2026) | PASS (tested, not certified) | <https://novtau.com/downloads/novtau-pla-rohs-test-report-S260525013001.pdf> |
| REACH SVHC (253 substances) | `S260525014001-1` | Tested PLA sample `NT-PLA-WH` ONLY (non-PLA families excluded) | Soar Testing Certification, 2026 (28 May 2026) | PASS (tested, not certified) | <https://novtau.com/downloads/novtau-pla-reach-svhc-test-report-S260525014001.pdf> |
| MSDS per EC 1272/2008 / GHS | `S260525015001-1` | Tested PLA sample `NT-PLA-WH` ONLY (grade SDS available on request) | Soar Testing Certification, 2026 (28 May 2026) | Non-hazardous (tested) | <https://novtau.com/downloads/novtau-pla-msds-S260525015001.pdf> |

## 4. Supply Thresholds & Freight Basis (Zero Pricing)

No pricing or quotation figures are published in this open dataset. Commercial terms are confirmed in a written quotation.

| Supply Track | MOQ Threshold | Assortment Rule | Lead Time | Packaging & Terms |
| --- | --- | --- | --- | --- |
| Wholesale Stock Filament | 100 spools | Mixed colors and materials allowed across the catalog | 3-7 business days | Vacuum-sealed with desiccant, kraft inner box (21.1 x 19.8 x 6.3 cm), 10/carton |
| Private Label / OEM | 500 spools combined | Colors combined; Artwork -> Sample -> Confirm -> Production -> Shipment | 15-30 business days | Black/white/clear plastic, detachable, or kraft spools; full-print, logo label, or kraft boxes |
| Custom Pantone Color Matching | 200 spools / color | No color-matching fee (paired with private-label / OEM terms) | 15-30 business days | Matched to Pantone reference or physical swatch prior to bulk run |

Trade and freight options: Air, sea, and express under EXW, FOB, CIF, or DDP worldwide (Brazil export & DDP support available; any occasional local stock requires inquiry confirmation).

## Citation & Notice

> NOVTAU Engineering Team. (2027). 2027 Q1 Print Farm & OEM 3D Filament Engineering Benchmark Brief (Rev. 1.0, 61-Grade Catalog Dataset). Novtau Technology Co., Ltd. <https://novtau.com/resources/2027-q1-filament-engineering-benchmark> | Dataset Concept DOI: <https://doi.org/10.5281/zenodo.24856433> (`CC-BY-4.0`).

Nominative fair use notice: Bambu Lab, AMS, P1S, X1C, A1, Creality, CFS, QIDI, QIDI Box, Bambu Studio, and OrcaSlicer are trademarks of their respective owners. NOVTAU is not affiliated with, sponsored by, or endorsed by these companies. Hardware and slicer references describe physical spool clearance, routing guidance, and Generic preset alignment only.
