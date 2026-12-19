"""Build data/cpi-2012-2025.csv from Transparency International's CPI 2025 results workbook.
    python3 script/build_2012_2025.py        (standard library only)

Reads the "CPI Historical" sheet of archiv/CPI2025_Results.xlsx (downloaded from
https://images.transparencycdn.org/images/CPI2025_Results.xlsx) and writes one row per country and year,
2012-2025, with the values exactly as Transparency International gives them (0-100 scale). The workbook is
saved in Excel's "Strict" format, which common readers do not open, so this script reads the sheet XML directly.
The build stops if the header changes, a country-year repeats or a year has fewer than 160 countries.
"""
import collections, csv, pathlib, re, zipfile
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "archiv" / "CPI2025_Results.xlsx"
SHEET = "CPI Historical"
COLUMNS = {"Country / Territory": "country", "ISO3": "iso3", "Year": "year", "Region": "region", "CPI score": "score",
           "Rank": "rank", "Standard error": "standard_error", "Number of sources": "sources", "Lower CI": "lower_ci", "Upper CI": "upper_ci"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def local(tag):
    return tag.split("}")[-1]


def read_sheet(path, name):
    z = zipfile.ZipFile(path)
    strings = ["".join(t.text or "" for t in si.iter() if local(t.tag) == "t") for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    for s in ET.fromstring(z.read("xl/workbook.xml")).iter():
        if local(s.tag) == "sheet" and s.get("name") == name:
            rid = next(v for k, v in s.attrib.items() if k.endswith("}id"))
            target = rels[rid].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            break
    else:
        fail(f"no sheet {name!r}")
    rows = []
    for row in ET.fromstring(z.read(target)).iter():
        if local(row.tag) != "row":
            continue
        cells = {}
        for c in row:
            if local(c.tag) != "c":
                continue
            v = next((ch.text for ch in c if local(ch.tag) == "v"), None)
            if c.get("t") == "s" and v is not None:
                v = strings[int(v)]
            cells[re.match(r"[A-Z]+", c.get("r"))[0]] = v
        rows.append(cells)
    return rows


rows = read_sheet(SRC, SHEET)
header_i = next(i for i, r in enumerate(rows) if r.get("A") == "Country / Territory")
cols = {COLUMNS[v]: k for k, v in rows[header_i].items() if v in COLUMNS}
if set(cols) != set(COLUMNS.values()):
    fail(f"header changed: missing {set(COLUMNS.values()) - set(cols)}")


def num(v):
    if v in (None, "", "-"):
        return ""
    f = round(float(v), 6)
    return str(int(f)) if f == int(f) else str(f)


out, seen = [], set()
for r in rows[header_i + 1:]:
    if not r.get(cols["iso3"]):
        continue
    rec = {k: (r.get(c) or "").strip() for k, c in cols.items()}
    for k in ("score", "rank", "standard_error", "sources", "lower_ci", "upper_ci"):
        rec[k] = num(rec[k])
    key = (rec["iso3"], rec["year"])
    if key in seen:
        fail(f"repeated {key}")
    seen.add(key)
    out.append({k: rec[k] for k in COLUMNS.values()})
count = collections.Counter(r["year"] for r in out)
if sorted(count) != [str(y) for y in range(2012, 2026)] or min(count.values()) < 160:
    fail(f"years/countries: {sorted(count.items())}")
# A few countries are spelt differently in some years (e.g. "United States" in 2024): use each ISO3 code's latest name.
latest = {r["iso3"]: r["country"] for r in sorted(out, key=lambda r: r["year"])}
for r in out:
    r["country"] = latest[r["iso3"]]
out.sort(key=lambda r: (r["country"], r["year"]))
with open(ROOT / "data" / "cpi-2012-2025.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(COLUMNS.values()), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/cpi-2012-2025.csv: {len(out)} rows, {len(set(r['iso3'] for r in out))} countries")
