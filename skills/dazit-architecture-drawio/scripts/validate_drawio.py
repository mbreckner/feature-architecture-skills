#!/usr/bin/env python3
"""Validate a DaziT feature architecture .drawio (mxGraphModel) file.

Checks structure, references, geometry, the DaziT color palette, change
markers and edge routing (edges crossing unrelated elements).

Usage: python3 validate_drawio.py <file.drawio> [--no-layout]
"""
import sys
import xml.etree.ElementTree as ET

PALETTE = {
    "#e2e2e2": "existing component",
    "#d9d9d9": "existing/external element",
    "#f9cb9c": "changed",
    "#9fc5e8": "new",
    "#f2f2f2": "own Fachapplikation container",
    "#ffff00": "change marker",
    "#ff00ff": "release marker",
    "#cc0000": "deleted marker",
    "#ffffff": "note",
    "none": "no fill",
    "inherit": "inherited fill",
}
MARKED_FILLS = {"#f9cb9c", "#9fc5e8"}
MARKER_FILL = "#ffff00"
CONTAINER_HINT = "dashed=1"
CONNECTOR_STROKES = {
    "#666666": "existing/unchanged flow (grey)",
    "#ff9c51": "changed version/API flow (orange)",
    "#518ad6": "new publish/consume/call flow (blue)",
}

errors, warnings = [], []


def style_map(style):
    out = {}
    for part in (style or "").split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def fill_of(cell):
    return style_map(cell.get("style")).get("fillColor", "").lower()


def load(path):
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        errors.append(f"XML is not well-formed: {exc}")
        sys.exit(report())
    if root.tag != "mxGraphModel":
        errors.append(f"root element is <{root.tag}>, expected <mxGraphModel>")
    for attr, expected in (("background", "#FFFFFF"), ("grid", "1"),
                           ("guides", "1"), ("style", "default-style2")):
        if root.get(attr) != expected:
            warnings.append(
                f"mxGraphModel/@{attr} is {root.get(attr)!r}, DaziT files use {expected!r}")
    return root


def geometry(cell):
    g = cell.find("mxGeometry")
    if g is None:
        return None
    try:
        return (float(g.get("x", 0)), float(g.get("y", 0)),
                float(g.get("width", 0)), float(g.get("height", 0)))
    except ValueError:
        return None


def absolute_rects(cells):
    """Resolve vertex geometry to absolute coordinates via parent chain."""
    rects = {}

    def resolve(cid, seen=()):
        if cid in rects:
            return rects[cid]
        if cid in seen:
            return None
        cell = cells.get(cid)
        if cell is None or cell.get("vertex") != "1":
            return None
        g = geometry(cell)
        if g is None:
            return None
        x, y, w, h = g
        parent = resolve(cell.get("parent"), seen + (cid,))
        if parent:
            x += parent[0]
            y += parent[1]
        rects[cid] = (x, y, w, h)
        return rects[cid]

    for cid in cells:
        resolve(cid)
    return rects


def anchor(rect, sx, sy):
    x, y, w, h = rect
    return (x + w * sx, y + h * sy)


def seg_rect_hit(p, q, rect, margin=2.0):
    """True if segment p-q passes through the interior of rect."""
    x, y, w, h = rect
    x0, y0, x1, y1 = x + margin, y + margin, x + w - margin, y + h - margin
    if x1 <= x0 or y1 <= y0:
        return False
    (px, py), (qx, qy) = p, q
    dx, dy = qx - px, qy - py
    t0, t1 = 0.0, 1.0
    for d, lo, hi, s in ((dx, x0, x1, px), (dy, y0, y1, py)):
        if abs(d) < 1e-9:
            if s < lo or s > hi:
                return False
            continue
        a, b = (lo - s) / d, (hi - s) / d
        if a > b:
            a, b = b, a
        t0, t1 = max(t0, a), min(t1, b)
        if t0 > t1:
            return False
    return t1 - t0 > 1e-6


def rects_overlap(a, b, margin=1.0):
    return (a[0] + margin < b[0] + b[2] and b[0] + margin < a[0] + a[2] and
            a[1] + margin < b[1] + b[3] and b[1] + margin < a[1] + a[3])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    layout = "--no-layout" not in sys.argv
    if not args:
        print(__doc__)
        return 2
    path = args[0]
    root = load(path)

    cells = {}
    for cell in root.iter("mxCell"):
        cid = cell.get("id")
        if cid is None:
            errors.append("found an mxCell without an id")
            continue
        if cid in cells:
            errors.append(f"duplicate cell id {cid!r}")
        cells[cid] = cell

    for cid in ("0", "1"):
        if cid not in cells:
            errors.append(f"missing base cell id={cid!r} (root/layer)")

    vertices, edges = [], []
    for cid, cell in cells.items():
        parent = cell.get("parent")
        if cid != "0" and parent not in cells:
            errors.append(f"cell {cid}: parent {parent!r} does not exist")
        if cell.get("vertex") == "1":
            vertices.append(cid)
            if geometry(cell) is None:
                errors.append(f"vertex {cid}: missing or invalid mxGeometry")
            fill = fill_of(cell)
            if fill and fill not in PALETTE:
                warnings.append(
                    f"vertex {cid} ({cell.get('value') or ''!r:.40}): fillColor {fill} "
                    "is not part of the DaziT color code map")
        elif cell.get("edge") == "1":
            edges.append(cid)
            for end in ("source", "target"):
                ref = cell.get(end)
                if ref is None:
                    warnings.append(f"edge {cid}: no {end}; it is a floating edge")
                elif ref not in cells:
                    errors.append(f"edge {cid}: {end} {ref!r} does not exist")
            st = style_map(cell.get("style"))
            if st.get("shape") == "connector":
                stroke = st.get("strokeColor", "").lower()
                if stroke not in CONNECTOR_STROKES:
                    warnings.append(
                        f"edge {cid}: connector strokeColor {stroke!r} is not part "
                        "of the DaziT arrow color map (#666666, #ff9c51, #518ad6)")
            if st.get("endArrow", "none") == "none" and \
               st.get("startArrow", "none") == "none" and \
               st.get("dashed") != "1":
                warnings.append(f"edge {cid}: solid edge without an arrowhead")
            if st.get("endArrow") not in (None, "none") and \
               st.get("startArrow") not in (None, "none"):
                warnings.append(
                    f"edge {cid}: bidirectional arrows - verify this is intended")

    rects = absolute_rects(cells)

    markers = [cid for cid in vertices if fill_of(cells[cid]) == MARKER_FILL]
    marker_rects = [rects[c] for c in markers if c in rects]
    for cid in vertices:
        if fill_of(cells[cid]) not in MARKED_FILLS:
            continue
        style = cells[cid].get("style") or ""
        if CONTAINER_HINT in style:
            continue
        r = rects.get(cid)
        if not r:
            continue
        # small unlabeled sub-symbols (e.g. the db cylinder inside a component)
        # inherit the state of their component and carry no own marker
        if not (cells[cid].get("value") or "").strip() and r[2] <= 40 and r[3] <= 40:
            continue
        near = any(
            m[0] < r[0] + r[2] + 40 and r[0] - 40 < m[0] + m[2] and
            m[1] < r[1] + r[3] + 40 and r[1] - 40 < m[1] + m[3]
            for m in marker_rects)
        if not near:
            warnings.append(
                f"vertex {cid} ({(cells[cid].get('value') or '')[:40]!r}) is "
                "new/changed but has no yellow change marker nearby")

    if layout:
        obstacles = []
        for cid in vertices:
            style = cells[cid].get("style") or ""
            fill = fill_of(cells[cid])
            if CONTAINER_HINT in style or fill in (MARKER_FILL, "", "none"):
                continue
            # interface circles / async command rhombi are mounted on a
            # component border on purpose
            if "resizable=0" in style:
                continue
            if cid in rects and rects[cid][2] >= 20 and rects[cid][3] >= 20:
                obstacles.append(cid)

        for a_i, a in enumerate(obstacles):
            for b in obstacles[a_i + 1:]:
                if cells[a].get("parent") == b or cells[b].get("parent") == a:
                    continue
                if rects_overlap(rects[a], rects[b]):
                    warnings.append(
                        f"elements {a} ({(cells[a].get('value') or '')[:30]!r}) and "
                        f"{b} ({(cells[b].get('value') or '')[:30]!r}) overlap")

        for cid in edges:
            cell = cells[cid]
            src, tgt = cell.get("source"), cell.get("target")
            if src not in rects or tgt not in rects:
                continue
            st = style_map(cell.get("style"))
            try:
                p0 = anchor(rects[src], float(st.get("exitX", 0.5)),
                            float(st.get("exitY", 0.5)))
                p1 = anchor(rects[tgt], float(st.get("entryX", 0.5)),
                            float(st.get("entryY", 0.5)))
            except ValueError:
                continue
            pts = [p0]
            g = cell.find("mxGeometry")
            arr = g.find("Array") if g is not None else None
            if arr is not None:
                for pt in arr.findall("mxPoint"):
                    try:
                        pts.append((float(pt.get("x", 0)), float(pt.get("y", 0))))
                    except ValueError:
                        pass
            pts.append(p1)
            hit = set()
            for i in range(len(pts) - 1):
                for o in obstacles:
                    if o in (src, tgt) or o in hit:
                        continue
                    if seg_rect_hit(pts[i], pts[i + 1], rects[o], margin=3.0):
                        hit.add(o)
            for o in sorted(hit):
                warnings.append(
                    f"edge {cid} ({src}->{tgt}) is routed through unrelated element "
                    f"{o} ({(cells[o].get('value') or '')[:30]!r}) - reroute it")

    print(f"{path}: {len(vertices)} vertices, {len(edges)} edges, "
          f"{len(markers)} change markers")
    return report()


def report():
    for e in errors:
        print(f"ERROR   {e}")
    for w in warnings:
        print(f"WARNING {w}")
    if not errors and not warnings:
        print("OK - no findings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
