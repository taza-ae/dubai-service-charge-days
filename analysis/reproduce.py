"""Rebuild and verify the supplementary data and figures. Python 3.9+."""
import argparse
import csv
import io
from itertools import combinations
from pathlib import Path
from statistics import median
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import hashlib
import json
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data", type=Path, default=HERE.parent / "data.csv")
parser.add_argument("--check", action="store_true", help="Compare all files without writing")
parser.add_argument("--inputs", type=Path, help="Optional parent folder of pinned source repositories")
args = parser.parse_args()
with args.data.open(encoding="utf-8-sig", newline="") as stream:
    base = list(csv.DictReader(stream))

def source(name):
    specs = json.loads((HERE / "inputs.json").read_text(encoding="utf-8"))
    spec, = (s for s in specs if s["path"] == f"data/{name}.csv")
    if args.inputs:
        raw = (args.inputs / spec["repository"].split("/")[-1] / spec["path"]).read_bytes()
    else:
        with urlopen(spec["url"], timeout=90) as stream:
            raw = stream.read()
    if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
        raise ValueError("Unexpected input for " + name)
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


def table(name, rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", text.getvalue())


INK, MUTED, TEAL, ORANGE, RULE = "#132d38", "#49616c", "#00766a", "#b44a24", "#d5dfdf"
svg = []


def label(x, y, text, size=21, color=INK, weight=400, anchor="start"):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{escape(str(text))}</text>')


def line(x1, y1, x2, y2, color=RULE, width=1):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" '
               f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def dot(x, y, color=TEAL, radius=7):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def begin(height, section, title, subtitle):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 {height}" '
                f'width="1060" height="{height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>',
                '<rect width="100%" height="100%" fill="#fbfaf6"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    label(38, 45, "TAZA     /     DUBAI     +     " + section.upper(), 18, TEAL, 700)
    label(38, 98, title, 37, INK, 700)
    label(38, 138, subtitle, 21, MUTED)


def finish(name, height, credit):
    line(38, height - 66, 1022, height - 66)
    label(38, height - 26, credit, 17, MUTED)
    svg.append("</g></svg>")
    text = "\n".join(svg)
    ET.fromstring(text)
    save(name + ".svg", text)


areas = {r["area"]: r for r in source("areas")}
windows = {r["area"]: r for r in source("areas-levels")}
assert len(areas) == len(base) == len(windows) == 26
rows = []
for r in base:
    name = r["area"]
    area, window = areas[name], windows[name]
    assert int(r["buildings"]) == int(window["buildings"]) == int(area["buildings"])
    assert int(r["contracts"]) == int(area["rental_contracts"])
    share = float(area["service_charge_share_of_rent_pct"])
    before, after = (float(window["sc_share_" + t]) for t in ("before", "now"))
    assert share == float(r["rent_share_pct"]) and round(share * 3.65, 3) == float(r["rent_days"])
    rows.append(dict(area=name, buildings=int(r["buildings"]), contracts=int(r["contracts"]),
                     median_charge_aed_sqft=float(area["service_charge_median_aed_sqft"]),
                     weighted_rent_aed_sqft=float(area["rent_aed_sqft"]), rent_share_pct=share,
                     annual_days=float(r["rent_days"]), winter_days=round(before*3.65, 3),
                     autumn_days=round(after*3.65, 3), change_days=round((after-before)*3.65, 3)))
assert sum(r["contracts"] for r in rows) == 55298
assert all(r["change_days"] > 0.365 for r in rows)
table("areas", rows)

def compare(left, right):
    charge = left["median_charge_aed_sqft"] - right["median_charge_aed_sqft"]
    days = round(left["annual_days"] - right["annual_days"], 3)
    if charge == 0 or days == 0:
        return "tie"
    return "opposite" if charge * days < 0 else "same"


pairs = []
for a, b in combinations(rows, 2):
    assert a["annual_days"] <= b["annual_days"]
    pairs.append(dict(fewer_days_or_tied=a["area"], more_days_or_tied=b["area"],
                      days_apart=round(b["annual_days"]-a["annual_days"], 3),
                      second_minus_first_charge_aed_sqft=round(
                          b["median_charge_aed_sqft"]-a["median_charge_aed_sqft"], 2),
                      comparison=compare(a, b)))
assert len(pairs) == 325
table("pairs", pairs)
tests = []
for n in (5, 10, 15, 20, 30):
    group = [r for r in rows if r["buildings"] >= n]
    comparisons = [compare(a, b) for a, b in combinations(group, 2)]
    eligible = len(comparisons) - comparisons.count("tie")
    tests.append(dict(min_buildings=n, areas=len(group), pairs=len(comparisons),
                      ties=comparisons.count("tie"), comparable=eligible,
                      opposite=comparisons.count("opposite"),
                      opposite_pct=round(100*comparisons.count("opposite")/eligible, 2),
                      at_least_20_pct=sum(r["rent_share_pct"] >= 20 for r in group),
                      min_days=min(r["annual_days"] for r in group),
                      max_days=max(r["annual_days"] for r in group),
                      median_change_days=round(median(r["change_days"] for r in group), 4)))
table("thresholds", tests)

levels = {r["scope"]: r for r in source("city-levels")}
city = []
for r in source("city"):
    s = levels[r["scope"]]
    assert int(s["contracts"]) == int(r["rental_contracts"])
    assert int(s["sales"]) == int(r["sales"]) and int(s["pairs"]) == int(r["building_size_pairs"])
    city.append(dict(scope=r["scope"], buildings=int(r["buildings"]), contracts=int(s["contracts"]),
                     sales=int(s["sales"]), pairs=int(s["pairs"]),
                     winter_days=round(float(s["sc_share_pre"]) * 3.65, 4),
                     annual_days=round(float(r["service_charge_share_of_rent_pct"]) * 3.65, 4),
                     autumn_days=round(float(s["sc_share_now"]) * 3.65, 4)))
# The published size rows do not exhaust the reported overall count.
assert city[0]["contracts"] == 59819
assert sum(t["contracts"] for t in city[1:]) == 59769
assert sum(t["sales"] for t in city[1:]) == 15309 and city[0]["sales"] == 15327
assert sum(t["pairs"] for t in city[1:]) == 1129 and city[0]["pairs"] == 1131
print("Source note: the four size rows leave 50 contracts, 18 sales and two pairs unallocated.")
table("city", city)

height = 1280
begin(height, "Service charges", "The share of rent rose in all 26 areas",
      "Days of gross rent equivalent to the annual service charge  /  Sorted by full-year share")
for x, legend, color in ((390, "Dec 2025 – Feb 2026", TEAL), (689, "Sep – Nov 2026", ORANGE)):
    dot(x, 183, color)
    label(x+18, 190, legend, 19, color, 700)
label(38, 239, "Market area", 19, MUTED, 700)
label(1015, 239, "Change", 19, MUTED, 700, "end")
def xpos(days):
    return 380 + (days-40)*11.4
for tick in range(40, 86, 10):
    x = xpos(tick)
    line(x, 253, x, 1188, RULE, 2)
    label(x, 239, tick, 19, MUTED, 600, "middle")
for i, r in enumerate(rows):
    y = 270 + 36*i
    x1, x2 = (xpos(r[k]) for k in ("winter_days", "autumn_days"))
    label(38, y+7, r["area"], 20)
    line(x1, y, x2, y, "#a2afae", 4)
    dot(x1, y, TEAL)
    dot(x2, y, ORANGE)
    label(1015, y+7, "+" + str(round(r["change_days"])) + " days", 19, INK, 600, "end")
finish("windows", height, "Taza  /  Dubai Land Department   •   Matched samples   •   Changes use unrounded day equivalents.")

height = 695
begin(height, "Costs and rents", "A lower rate can still take more of the rent",
      "Annual service charge in days of rent  /  One point per area, year to November 2026")
for d in range(45, 81, 5):
    y = 525 - 9.2*(d - 45)
    line(100, y, 1006, y)
    label(76, y+6, d, 18, MUTED, anchor="end")
for c in range(12, 25, 2):
    label(100+75*(c-12), 559, c, 18, MUTED, anchor="middle")
label(550, 601, "Median annual charge per square foot, AED", 20, INK, 600, "middle")
special = {"International City": (14, 6, "start"), "Palm Jumeirah": (-16, 6, "end"),
           "Downtown Dubai": (0, 32, "middle"), "Business Bay": (16, 6, "start"),
           "DAMAC Hills": (0, -20, "middle")}
for r in rows:
    x, y = 100 + 75*(r["median_charge_aed_sqft"]-12), 525 - 9.2*(r["annual_days"]-45)
    if r["area"] in special:
        dot(x, y, ORANGE, 8)
        dx, dy, pos = special[r["area"]]
        label(x+dx, y+dy, r["area"], 19, ORANGE, 700, pos)
    else:
        dot(x, y, TEAL)
finish("rates", height, "Taza  /  Dubai Land Department   •   Median building rate on x-axis, contract-weighted share on y-axis.")
