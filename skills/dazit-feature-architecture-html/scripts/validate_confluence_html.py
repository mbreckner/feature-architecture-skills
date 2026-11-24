#!/usr/bin/env python3
"""Validate the Confluence storage-format HTML fragment of a DaziT feature
architecture column.

Usage: python3 validate_confluence_html.py <file.html>
"""
import re
import sys
import xml.etree.ElementTree as ET

NS = ('xmlns:ac="http://atlassian.com/content" '
      'xmlns:ri="http://atlassian.com/resource/identifier" '
      'xmlns:at="http://atlassian.com/schema"')

# HTML entities Confluence storage format tolerates but XML does not
ENTITIES = {"nbsp": "\u00a0", "ndash": "\u2013", "mdash": "\u2014",
            "rsquo": "\u2019", "lsquo": "\u2018", "ldquo": "\u201c",
            "rdquo": "\u201d", "hellip": "\u2026", "middot": "\u00b7",
            "times": "\u00d7", "rarr": "\u2192", "larr": "\u2190",
            "deg": "\u00b0", "euro": "\u20ac", "copy": "\u00a9",
            "reg": "\u00ae", "trade": "\u2122", "laquo": "\u00ab",
            "raquo": "\u00bb", "bull": "\u2022", "shy": "\u00ad"}

errors, warnings = [], []


def protect_cdata(text):
    """Replace CDATA bodies by placeholders so text checks skip raw code."""
    blocks = []

    def sub(match):
        blocks.append(match.group(0))
        return f"<!--CDATA{len(blocks) - 1}-->"

    return re.sub(r"<!\[CDATA\[.*?\]\]>", sub, text, flags=re.S), blocks


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    raw = open(path, encoding="utf-8").read()

    if re.search(r"<\s*(html|body|head)\b", raw, re.I):
        errors.append("fragment contains <html>/<head>/<body>; the column must "
                      "be a bare div.content-wrapper fragment")
    if not raw.lstrip().startswith('<div class="content-wrapper"'):
        errors.append('fragment does not start with <div class="content-wrapper">')
    if not raw.rstrip().endswith("</div>"):
        errors.append("fragment does not end with </div>")

    body, cdata = protect_cdata(raw)

    for match in re.finditer(r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)"
                             r"([a-zA-Z]+;)?", body):
        name = (match.group(1) or "").rstrip(";")
        if name not in ENTITIES:
            line = body.count("\n", 0, match.start()) + 1
            errors.append(f"line {line}: unescaped '&' or unknown entity "
                          f"'&{name or ''}' outside CDATA")

    for i, block in enumerate(cdata):
        if block.count("]]>") > 1:
            errors.append(f"CDATA block {i} contains a nested ']]>' terminator")

    # well-formedness with the Confluence namespaces bound
    resolved = raw
    for name, char in ENTITIES.items():
        resolved = re.sub(rf"&{name};(?![^<]*\]\]>)", char, resolved)
    wrapped = f"<root {NS}>{resolved}</root>"
    root = None
    try:
        root = ET.fromstring(wrapped)
    except ET.ParseError as exc:
        errors.append(f"not well-formed XHTML: {exc}")

    macro_ids, macros = [], []
    if root is not None:
        for macro in root.iter("{http://atlassian.com/content}structured-macro"):
            name = macro.get("{http://atlassian.com/content}name")
            macros.append(name)
            mid = macro.get("{http://atlassian.com/content}macro-id")
            if mid:
                macro_ids.append(mid)
            params = {
                p.get("{http://atlassian.com/content}name"): (p.text or "")
                for p in macro.findall("{http://atlassian.com/content}parameter")}
            if name == "drawio":
                for required in ("diagramName", "revision"):
                    if not params.get(required):
                        errors.append(f"drawio macro: missing parameter "
                                      f"'{required}'")
            if name == "code":
                if not params.get("language"):
                    warnings.append("code macro without a 'language' parameter")
                if macro.find(
                        "{http://atlassian.com/content}plain-text-body") is None:
                    errors.append("code macro without <ac:plain-text-body>")

        dupes = {m for m in macro_ids if macro_ids.count(m) > 1}
        for d in sorted(dupes):
            errors.append(f"duplicate ac:macro-id {d!r}")

        if "drawio" not in macros:
            warnings.append("no drawio macro found in the column")

        tables = root.findall(".//table")
        if not tables:
            errors.append("no table found; the numbered change table is required")
        change_rows = 0
        change_table = root.find("./div/table")
        if change_table is None:
            errors.append("no top-level component change table found")
        else:
            rows = change_table.findall("./tbody/tr") + change_table.findall("./tr")
            headers = [
                "".join(th.itertext()).strip()
                for th in rows[0].findall("th")
            ] if rows else []
            if headers != ["#", "Component", "FF?", "Description"]:
                errors.append("change table headers must be "
                              "# | Component | FF? | Description")
            identifiers = set()
            for tr in rows:
                tds = tr.findall("td")
                if not tds:
                    continue
                identifier = "".join(tds[0].itertext()).strip()
                if not re.fullmatch(r"\d+[a-z]?", identifier):
                    errors.append(f"invalid change identifier {identifier!r}")
                    continue
                change_rows += 1
                if identifier in identifiers:
                    errors.append(f"duplicate change identifier {identifier!r}")
                identifiers.add(identifier)
                if len(tds) != 4:
                    errors.append(f"change {identifier}: expected 4 cells "
                                  "(# | Component | FF? | Description)")
                    continue
                number = tds[0].find("strong")
                if number is None or "".join(number.itertext()).strip() != identifier:
                    errors.append(f"change {identifier}: wrap the number in <strong>")
                if not "".join(tds[1].itertext()).strip():
                    errors.append(f"change {identifier}: empty Component cell")
                flag = "".join(tds[2].itertext()).strip()
                if flag not in ("Yes", "No", "TBD"):
                    errors.append(f"change {identifier}: FF? must be Yes, No or TBD")
                if not "".join(tds[3].itertext()).strip():
                    errors.append(f"change {identifier}: empty Description cell")
        if change_rows == 0:
            errors.append("no numbered component change rows found")
        else:
            print(f"{path}: {len(tables)} tables, {change_rows} numbered change "
                  f"rows, {len(macros)} macros ({', '.join(sorted(set(macros)))})")

    for e in errors:
        print(f"ERROR   {e}")
    for w in warnings:
        print(f"WARNING {w}")
    if not errors and not warnings:
        print("OK - no findings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
