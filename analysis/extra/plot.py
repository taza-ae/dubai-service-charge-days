"""Draw the supplementary figure from the published analysis tables. Python 3.9+."""
import argparse
import csv
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--inputs", type=Path, default=HERE.parent, help="Folder of analysis tables")
parser.add_argument("--check", action="store_true", help="Compare the SVG without writing")
args = parser.parse_args()


def read(name):
    with (args.inputs / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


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


rows = read("pairs.csv")
valid = [r for r in rows if r["comparison"] != "tie"]
assert len(rows) == 325 and len(valid) == 321
height = 626
begin(height, "Service charges", "A lower rate often costs more days of rent",
      "Pairs in which the lower median charge per square foot takes more days of annual rent")
label(38, 202, "Gap in days of rent", 20, INK, 700)
label(1018, 202, "Pairs", 20, INK, 700, "end")
def xpos(percentage):
    return 272 + 5.75*percentage
for tick in (0, 25, 50, 75, 100):
    x = xpos(tick)
    label(x, 202, f"{tick}%", 18, MUTED, anchor="middle")
    line(x, 219, x, 485, INK if tick == 50 else RULE, 2 if tick == 50 else 1)
count = total = 0
for i, name in enumerate(("Under 7 days", "7 to under 14", "14 to under 21", "21 days or more")):
    group = [r for r in valid if min(3, int(float(r["days_apart"])//7)) == i]
    opposite = sum(float(r["second_minus_first_charge_aed_sqft"]) < 0 for r in group)
    assert opposite == sum(r["comparison"] == "opposite" for r in group)
    count += opposite
    total += len(group)
    share = 100 * opposite / len(group)
    y = 254 + 68*i
    line(xpos(0), y, xpos(100), y, "#e3e9e6", 32)
    line(xpos(0), y, xpos(share), y, TEAL, 32)
    label(38, y+7, name, 21)
    label(xpos(share)-14, y+7, f"{share:.1f}%", 20, "#ffffff", 700, "end")
    label(1018, y+7, f"{opposite} of {len(group)}", 21, INK, 700, "end")
assert (count, total) == (211, 321)
label(38, 525, "Each pair appears once. Four pairs tied on at least one measure and are excluded.", 20, MUTED)
finish("chart", height, "Taza  /  Dubai Land Department   •   26 market areas   •   December 2025 to November 2026")
