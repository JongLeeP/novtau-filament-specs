#!/usr/bin/env python
"""Validate the NOVTAU open filament dataset package before publishing.

Checks, in order:
  1. every declared file exists and parses (JSON, CSV, CFF as YAML, schema as JSON);
  2. the JSON validates against schema/novtau-specs.schema.json
     (uses the `jsonschema` package when installed, otherwise structural checks only);
  3. skuCount == len(skus) == 61 and the CSV carries the same 61 SKU ids in the same order;
  4. CSV and JSON agree field by field (name, category, temperatures, colour codes/hex);
  5. zero-price and zero-confidentiality assertions: no price/cost/quotation keys,
     no currency amounts, no contact/PII/credential keys, no private-directory paths;
  6. every URL is absolute https on novtau.com and every TDS URL ends in .pdf;
  7. colour codes are unique, hex values match #rrggbb, and the colour total is 477.

Usage:
  python -X utf8 validate.py
  python -X utf8 validate.py --root . --quiet
Exit code 0 = all checks pass, 1 = at least one failure.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKU_TOTAL = 61
COLOR_TOTAL = 477
LICENCE = "CC-BY-4.0"

PRICE_KEYS = re.compile(
    r"(price|pricing|cost|quotation|quote|usd|rmb|cny|eur|margin|discount|amount|msrp|fob|exw)",
    re.IGNORECASE,
)
PII_KEYS = re.compile(
    r"(email|phone|mobile|contact|wechat|whatsapp|address|token|password|secret|api[_-]?key|"
    r"tax[_-]?id|bank|account|customer|buyer|lead)",
    re.IGNORECASE,
)
CURRENCY_AMOUNT = re.compile(r"(?:[$€£¥]\s?\d|\d+(?:\.\d+)?\s?(?:usd|rmb|cny|eur|元|美元))", re.IGNORECASE)
PRIVATE_PATH = re.compile(r"(^|[/\\])_private([/\\]|$)|ledger\.json|directory-accounts", re.IGNORECASE)
HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")

CSV_COLUMNS = [
    "sku_id",
    "sku_name",
    "category",
    "grade_id",
    "diameter",
    "diameter_mm",
    "tolerance_mm",
    "net_weight",
    "spool",
    "nozzle_temp_c",
    "bed_temp_c",
    "drying",
    "print_speed",
    "shore_hardness",
    "color_count",
    "color_codes",
    "color_names",
    "tds_doc_id",
    "tds_url",
]

REQUIRED_FILES = [
    "README.md",
    "METHODOLOGY.md",
    "LICENSE",
    "CITATION.cff",
    "json/novtau-specs.json",
    "csv/novtau-specs.csv",
    "schema/novtau-specs.schema.json",
    "validate.py",
]


class Checker:
    def __init__(self, root: Path, quiet: bool = False) -> None:
        self.root = root
        self.quiet = quiet
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.passed = 0

    def ok(self, label: str, detail: str = "") -> None:
        self.passed += 1
        if not self.quiet:
            print(f"  PASS  {label}{(' — ' + detail) if detail else ''}")

    def fail(self, label: str, detail: str = "") -> None:
        self.failures.append(f"{label}{(' — ' + detail) if detail else ''}")
        if not self.quiet:
            print(f"  FAIL  {label}{(' — ' + detail) if detail else ''}")

    def warn(self, label: str, detail: str = "") -> None:
        self.warnings.append(f"{label}{(' — ' + detail) if detail else ''}")
        if not self.quiet:
            print(f"  WARN  {label}{(' — ' + detail) if detail else ''}")

    def check(self, cond: bool, label: str, detail: str = "") -> bool:
        if cond:
            self.ok(label, detail)
        else:
            self.fail(label, detail)
        return cond

    # ---------------------------------------------------------------- helpers
    def walk_keys(self, node, path=""):
        if isinstance(node, dict):
            for key, val in node.items():
                yield path, key, val
                yield from self.walk_keys(val, f"{path}.{key}" if path else key)
        elif isinstance(node, list):
            for idx, val in enumerate(node):
                yield from self.walk_keys(val, f"{path}[{idx}]")


def load_cff(text: str) -> dict:
    try:
        import yaml  # type: ignore

        return yaml.safe_load(text) or {}
    except Exception:  # noqa: BLE001 - CFF is simple enough for a fallback parse
        out: dict = {}
        for line in text.splitlines():
            m = re.match(r"^([A-Za-z0-9\-]+):\s*(.+)$", line)
            if m and not m.group(2).startswith(("|", ">")):
                out[m.group(1)] = m.group(2).strip().strip('"')
        return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Validate the NOVTAU open dataset package.")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent), help="package root")
    ap.add_argument("--quiet", action="store_true", help="only print failures")
    args = ap.parse_args(argv)

    root = Path(args.root)
    chk = Checker(root, args.quiet)

    print(f"Validating NOVTAU open dataset package at {root}")
    print("\n[1] required files")

    for rel in REQUIRED_FILES:
        chk.check((root / rel).is_file(), f"file exists: {rel}")

    print("\n[2] parse JSON / CSV / CFF / schema")

    try:
        data = json.loads((root / "json/novtau-specs.json").read_text(encoding="utf-8"))
        chk.ok("parsed json/novtau-specs.json")
    except Exception as exc:  # noqa: BLE001
        chk.fail("parsed json/novtau-specs.json", str(exc))
        return 1

    try:
        schema = json.loads((root / "schema/novtau-specs.schema.json").read_text(encoding="utf-8"))
        chk.ok("parsed schema/novtau-specs.schema.json")
    except Exception as exc:  # noqa: BLE001
        chk.fail("parsed schema/novtau-specs.schema.json", str(exc))
        return 1

    import csv as csvmod

    with (root / "csv/novtau-specs.csv").open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csvmod.DictReader(fh))
    chk.check(bool(rows), "parsed csv/novtau-specs.csv", f"{len(rows)} rows")

    cff = load_cff((root / "CITATION.cff").read_text(encoding="utf-8"))
    chk.check(cff.get("license") == LICENCE, "CITATION.cff license is CC-BY-4.0", str(cff.get("license")))
    chk.check(bool(cff.get("title")), "CITATION.cff has a title")
    chk.check(bool(cff.get("version")), "CITATION.cff has a version", str(cff.get("version")))

    print("\n[3] schema conformance")
    try:
        import jsonschema  # type: ignore

        validator = jsonschema.Draft7Validator(schema)
        errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
        if errors:
            for err in errors[:5]:
                loc = "/".join(str(p) for p in err.path) or "<root>"
                chk.fail("jsonschema validation", f"{loc}: {err.message}")
        else:
            chk.ok("jsonschema validation (Draft7Validator)", f"{len(data.get('skus', []))} SKUs clean")
    except ImportError:
        chk.warn("jsonschema not installed", "structural checks below still apply")
        for key in schema.get("required", []):
            chk.check(key in data, f"required top-level key: {key}")

    print("\n[4] dataset shape")

    skus = data.get("skus") or []
    chk.check(data.get("skuCount") == SKU_TOTAL, f"skuCount == {SKU_TOTAL}", str(data.get("skuCount")))
    chk.check(len(skus) == SKU_TOTAL, f"len(skus) == {SKU_TOTAL}", str(len(skus)))
    chk.check(len(rows) == SKU_TOTAL, f"CSV row count == {SKU_TOTAL}", str(len(rows)))
    chk.check(data.get("licence") == LICENCE, "dataset licence is CC-BY-4.0", str(data.get("licence")))
    chk.check(
        data.get("schemaVersion") == "1.0.0",
        "schemaVersion matches the published schema contract",
        str(data.get("schemaVersion")),
    )

    json_ids = [s.get("skuId") for s in skus]
    csv_ids = [r.get("sku_id") for r in rows]
    chk.check(len(set(json_ids)) == len(json_ids), "JSON skuId values are unique", f"{len(set(json_ids))} distinct")
    chk.check(json_ids == csv_ids, "JSON and CSV SKU order is identical")

    colors = [c for s in skus for c in s.get("colors", [])]
    chk.check(len(colors) == COLOR_TOTAL, f"total colours == {COLOR_TOTAL}", str(len(colors)))
    codes = [c.get("code") for c in colors]
    chk.check(len(set(codes)) == len(codes), "colour codes are globally unique", f"{len(set(codes))} distinct")
    bad_hex = [c.get("code") for c in colors if c.get("hex") is not None and not HEX_RE.match(str(c.get("hex")))]
    chk.check(not bad_hex, "every hex matches #rrggbb", ", ".join(bad_hex[:5]))

    count_mismatch = [s.get("skuId") for s in skus if s.get("colorCount") != len(s.get("colors", []))]
    chk.check(not count_mismatch, "colorCount equals len(colors)", ", ".join(count_mismatch[:5]))

    print("\n[5] CSV / JSON field agreement")

    by_id = {s.get("skuId"): s for s in skus}
    drift: list[str] = []
    for row in rows:
        sku = by_id.get(row.get("sku_id"))
        if not sku:
            drift.append(f"{row.get('sku_id')}: missing in JSON")
            continue
        spec = sku.get("specifications", {})
        pairs = [
            (row.get("sku_name"), sku.get("skuName")),
            (row.get("category"), sku.get("category")),
            (row.get("grade_id"), sku.get("gradeId")),
            (row.get("diameter"), spec.get("diameter")),
            (row.get("diameter_mm"), spec.get("diameterMm")),
            (row.get("tolerance_mm"), spec.get("toleranceMm")),
            (row.get("net_weight"), spec.get("netWeight")),
            (row.get("spool"), spec.get("spool")),
            (row.get("nozzle_temp_c"), spec.get("nozzleTempC")),
            (row.get("bed_temp_c"), spec.get("bedTempC")),
            (row.get("drying"), spec.get("drying")),
            (row.get("print_speed"), spec.get("printSpeed")),
            (row.get("shore_hardness"), sku.get("hardness")),
            (row.get("tds_doc_id"), sku.get("tds", {}).get("docId")),
            (row.get("tds_url"), sku.get("tds", {}).get("url")),
        ]
        for left, right in pairs:
            if (left or "") != (right or ""):
                drift.append(f"{row.get('sku_id')}: '{left}' != '{right}'")
        if str(row.get("color_count")) != str(sku.get("colorCount")):
            drift.append(f"{row.get('sku_id')}: color_count {row.get('color_count')} != {sku.get('colorCount')}")
        if (row.get("color_codes") or "").split() != [c.get("code") for c in sku.get("colors", [])]:
            drift.append(f"{row.get('sku_id')}: color_codes differ")
        if (row.get("color_names") or "").split("; ") != [c.get("name") for c in sku.get("colors", [])]:
            drift.append(f"{row.get('sku_id')}: color_names differ")
    chk.check(not drift, "CSV mirrors JSON field by field", "; ".join(drift[:4]))

    print("\n[6] zero-price / zero-confidentiality assertions")

    price_hits, pii_hits = [], []
    for path, key, _val in chk.walk_keys(data):
        if PRICE_KEYS.search(key):
            price_hits.append(f"{path}.{key}" if path else key)
        if PII_KEYS.search(key):
            pii_hits.append(f"{path}.{key}" if path else key)
    chk.check(not price_hits, "no price/cost/quotation keys in JSON", ", ".join(price_hits[:5]))
    chk.check(not pii_hits, "no contact/PII/credential keys in JSON", ", ".join(pii_hits[:5]))

    blob_json = json.dumps(data, ensure_ascii=False)
    money = CURRENCY_AMOUNT.findall(blob_json)
    chk.check(not money, "no currency amounts anywhere in JSON", ", ".join(money[:5]))

    blob_csv = (root / "csv/novtau-specs.csv").read_text(encoding="utf-8-sig")
    money_csv = CURRENCY_AMOUNT.findall(blob_csv)
    chk.check(not money_csv, "no currency amounts in CSV", ", ".join(money_csv[:5]))

    header = (root / "csv/novtau-specs.csv").read_text(encoding="utf-8-sig").splitlines()[0].strip()
    chk.check(
        [c.strip() for c in header.split(",")] == CSV_COLUMNS,
        "CSV header equals the published 19-column contract",
    )

    private_hits = [
        rel
        for rel in REQUIRED_FILES
        if rel != "validate.py"  # the checker itself names the pattern it bans
        and (root / rel).is_file()
        and PRIVATE_PATH.search((root / rel).read_text(encoding="utf-8", errors="ignore"))
    ]
    chk.check(not private_hits, "no _private path or ledger reference in shipped files", ", ".join(private_hits[:4]))

    print("\n[7] URLs")

    urls: list[str] = [str(data.get("homepage", ""))]
    for sku in skus:
        urls.append(str(sku.get("tds", {}).get("url", "")))

    def on_novtau(url: str) -> bool:
        from urllib.parse import urlsplit

        parts = urlsplit(url)
        host = (parts.hostname or "").lower()
        return parts.scheme == "https" and (host == "novtau.com" or host.endswith(".novtau.com"))

    bad_urls = [u for u in urls if not on_novtau(u)]
    chk.check(not bad_urls, "every URL is absolute https on novtau.com", ", ".join(bad_urls[:4]))
    bad_pdf = [u for u in urls[1:] if not u.endswith(".pdf")]
    chk.check(not bad_pdf, "every TDS URL ends in .pdf", ", ".join(bad_pdf[:4]))
    chk.check(len({u for u in urls[1:]}) == SKU_TOTAL, "61 distinct TDS PDF URLs", str(len(set(urls[1:]))))

    print("\n[8] methodology honesty")

    meth = data.get("methodology", {})
    chk.check(bool(meth.get("boundary")), "methodology.boundary present")
    chk.check(len(meth.get("sources", [])) >= 3, "methodology lists at least 3 sources")
    lowered = (json.dumps(meth, ensure_ascii=False) + data.get("typicalValuesNotice", "")).lower()
    chk.check("typical" in lowered, "typical-values wording present")
    lab_words = [
        w for w in ("colorimeter", "spectrophotometer", "delta-e", "δe", "lab-measured", "certified colour") if w in lowered
    ]
    chk.check(not lab_words, "no laboratory colorimetry claim in methodology/notice", ", ".join(lab_words))

    print("\n" + "=" * 68)
    total = chk.passed + len(chk.failures)
    if chk.failures:
        print(f"FAILED — {len(chk.failures)} of {total} checks failed:")
        for item in chk.failures:
            print(f"  - {item}")
        return 1
    print(f"ALL CHECKS PASSED — {chk.passed}/{total} checks, {len(chk.warnings)} warning(s)")
    for item in chk.warnings:
        print(f"  warn: {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
