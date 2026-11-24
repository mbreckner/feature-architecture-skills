#!/usr/bin/env python3
"""Cross-check the yellow change markers of a .drawio against the numbered
`# | Component | FF? | Description` table of the corresponding architecture HTML.

Usage: python3 check_markers.py <file.drawio> <file.html>
"""
import re
import sys
import xml.etree.ElementTree as ET

MARKER_FILL = "#ffff00"


def drawio_markers(path):
    root = ET.parse(path).getroot()
    found = []
    for cell in root.iter("mxCell"):
        style = (cell.get("style") or "").lower()
        if f"fillcolor={MARKER_FILL}" in style and cell.get("vertex") == "1":
            value = re.sub(r"<[^>]+>", "", cell.get("value") or "").strip()
            if value:
                found.append(value)
    return found


def html_numbers(path):
    html = open(path, encoding="utf-8").read()
    numbers = []
    for row in re.findall(r"<tr>(.*?)</tr>", html, re.S):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        if not cells:
            continue
        first = re.sub(r"<[^>]+>", "", cells[0]).strip()
        if re.fullmatch(r"\d+[a-z]?", first):
            numbers.append(first)
    return numbers


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    markers = drawio_markers(sys.argv[1])
    numbers = html_numbers(sys.argv[2])
    ms, ns = set(markers), set(numbers)

    print(f"diagram markers ({len(markers)} cells, {len(ms)} distinct): "
          f"{', '.join(sorted(ms))}")
    print(f"table rows      ({len(numbers)} rows, {len(ns)} distinct): "
          f"{', '.join(sorted(ns))}")

    rc = 0
    for missing in sorted(ms - ns):
        print(f"ERROR   marker {missing!r} has no row in the HTML table")
        rc = 1
    for missing in sorted(ns - ms):
        print(f"ERROR   table row {missing!r} has no marker in the diagram")
        rc = 1
    dupes = sorted({n for n in numbers if numbers.count(n) > 1})
    if dupes:
        print(f"WARNING duplicate table rows: {', '.join(dupes)}")
    if rc == 0:
        print("OK - markers and table rows match")
    return rc


if __name__ == "__main__":
    sys.exit(main())
