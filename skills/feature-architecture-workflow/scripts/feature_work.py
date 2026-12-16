#!/usr/bin/env python3
"""Manage review gates and version history in prezius-feature-work-mb."""

import argparse
from datetime import datetime
import hashlib
import html.entities
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


SKILL = Path(__file__).resolve().parents[1]
START = "<!-- feature-work:versions:start -->"
END = "<!-- feature-work:versions:end -->"
STATUS_START = "<!-- feature-work:status:start -->"
STATUS_END = "<!-- feature-work:status:end -->"
CATEGORIES = {
    "aks": "AKs", "business": "Business questions", "decisions": "Decisions",
    "components": "Component scope", "documentation": "Documentation", "release": "Release",
}
POINT_STATUSES = ("changed", "unchanged", "added", "removed", "initial", "pending")
NAMESPACES = (
    'xmlns:ac="http://atlassian.com/content" '
    'xmlns:ri="http://atlassian.com/resource/identifier" '
    'xmlns:at="http://atlassian.com/schema"'
)


def timestamp():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def feature_key(value):
    value = value.upper()
    if not re.fullmatch(r"DFEA-[1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("Feature key must be DFEA-<number>")
    return value


def resolve_repo(explicit=None):
    if explicit:
        root = Path(explicit).expanduser().resolve()
    elif (SKILL / "workspace-root").is_file():
        root = Path((SKILL / "workspace-root").read_text(encoding="utf-8").rstrip("\n")).resolve()
    else:
        root = SKILL.parents[1]
    if not (
        (root / ".git").exists()
        and (root / "feature-work").is_dir()
        and (root / "skills" / "feature-architecture-workflow" / "SKILL.md").is_file()
    ):
        raise ValueError("Workspace not found; pass --repo pointing to prezius-feature-work-mb")
    if (root / "feature-work").is_symlink():
        raise ValueError("feature-work must be inside the repository, not a symlink")
    return root


def inside(base, relative):
    relative = Path(relative)
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"Unsafe workspace path: {relative}")
    candidate = base / relative
    if (
        any((base / Path(*relative.parts[:index])).is_symlink()
            for index in range(len(relative.parts) + 1))
        or base.resolve() not in candidate.resolve().parents
    ):
        raise ValueError(f"Path leaves its workspace: {candidate}")
    return candidate


def write_atomic(path, text):
    if path.is_symlink():
        raise ValueError(f"Refusing to replace a symlink: {path}")
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, prefix=".feature-work-", delete=False,
    ) as stream:
        temporary = Path(stream.name)
        stream.write(text)
    try:
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def render_template(name, **values):
    text = (SKILL / "templates" / name).read_text(encoding="utf-8")
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", str(value))
    return text


def digest_files(files):
    digest = hashlib.sha256()
    for label, path in sorted(files):
        if path.is_symlink():
            raise ValueError(f"Source snapshots cannot contain symlinks: {path}")
        digest.update(label.encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def directory_files(directory):
    if directory.is_symlink():
        raise ValueError(f"Source snapshots cannot contain symlinks: {directory}")
    files = []
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Source snapshots cannot contain symlinks: {path}")
        if path.is_file():
            files.append((path.relative_to(directory).as_posix(), path))
    return files


def technical(directory, state):
    return inside(directory, "ai") if state["schema_version"] == 2 else directory


def assessment_template(state):
    return "assessment.md" if state["schema_version"] == 2 else "legacy-assessment.md"


def input_files(review, state):
    records = technical(review, state)
    prefix = "ai/" if state["schema_version"] == 2 else ""
    files = [
        ("assessment.md", review / "assessment.md"),
        *[(prefix + "sources/" + label, path)
          for label, path in directory_files(records / "sources")],
    ]
    if state["schema_version"] == 2:
        files.append(("ai/analysis.md", records / "analysis.md"))
    return files


def non_decision_input_digest(review, state):
    return digest_files(input_files(review, state))


def input_digest(review, decisions, state):
    return digest_files([*input_files(review, state), ("decisions.md", decisions)])


def markdown(value):
    return str(value).replace("|", "\\|").replace("\n", "<br/>")


def replace_marked(text, start, end, content, name):
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        raise ValueError(f"{name} markers are missing or changed; preserve manual edits")
    return text[:text.index(start) + len(start)] + "\n" + content + "\n" + text[text.index(end):]


def read_json(path):
    if path.is_symlink():
        raise ValueError(f"Refusing a symlink record: {path}")
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value


def record_fields(value, fields, label):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    for key, kind in fields.items():
        if key not in value or not isinstance(value[key], kind):
            raise ValueError(f"Invalid or missing {label}.{key}")


def text_list(value, label):
    if not isinstance(value, list) or any(
        not isinstance(item, str) or not item.strip() for item in value
    ):
        raise ValueError(f"{label} must be a list of nonempty text values")


def read_changes(path):
    record = read_json(path)
    record_fields(record, {
        "schema_version": int, "status": str, "summary": str, "baseline": dict,
        "categories": dict, "fa": dict, "artifact_changes": list, "corrections": list,
    }, "changes")
    record_fields(record["baseline"], {"kind": str, "path": (str, type(None)), "label": str}, "baseline")
    record_fields(record["fa"], {
        "baseline": (list, type(None)), "current": (list, type(None)), "points": list,
    }, "fa")
    for key in CATEGORIES:
        category = record["categories"].get(key)
        record_fields(category, {"status": str, "summary": str, "items": list}, key)
        for item in category["items"]:
            record_fields(item, {
                "id": str, "status": str, "before": str, "after": str, "note": str,
            }, f"{key} item")
    for inventory in ("baseline", "current"):
        for point in record["fa"][inventory] or []:
            record_fields(point, {"id": str}, f"fa.{inventory} point")
    for point in record["fa"]["points"]:
        record_fields(point, {
            "id": str, "status": str, "kind": str, "before": str, "after": str,
            "note": str, "related": list,
        }, "FA comparison point")
        text_list(point["related"], f"{point['id']} related IDs")
    for item in record["artifact_changes"]:
        record_fields(item, {"summary": str, "points": list, "authorization": str}, "artifact change")
        text_list(item["points"], "artifact change points")
    for item in record["corrections"]:
        record_fields(item, {"summary": str, "points": list, "artifacts": list}, "correction")
        text_list(item["points"], "correction points")
        text_list(item["artifacts"], "correction artifacts")
    return record


def json_text(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be nonempty text")


def point_sort(identifier):
    match = re.fullmatch(r"#([1-9][0-9]*)([a-z]?)([A-Z]?)", identifier)
    if not match:
        raise ValueError(f"Invalid FA point ID: {identifier!r}")
    return int(match[1]), match[2], match[3]


def element_text(element):
    parts = [element.text or ""]
    for child in element:
        parts.append(element_text(child))
        parts.append(child.tail or "")
    if element.tag in {"p", "li", "br", "tr", "h2", "h3", "h4", "h5", "h6"}:
        parts.append(" ")
    return "".join(parts)


def point_content(elements):
    references = []
    literals = []
    for element in elements:
        for node in element.iter():
            attributes = {
                key: value for key, value in node.attrib.items()
                if key in {"href", "src", "title", "start", "value", "rowspan", "colspan", "reversed"}
                or key.startswith("{http://atlassian.com/resource/identifier}")
                or key == "{http://atlassian.com/content}name"
            }
            if attributes:
                references.append({"tag": node.tag, "attributes": attributes})
            if node.tag in {"pre", "code", "{http://atlassian.com/content}plain-text-body"}:
                literals.append({"tag": node.tag, "text": "".join(node.itertext())})
    return {
        "text": re.sub(r"\s+", " ", " ".join(element_text(e) for e in elements)).strip(),
        "references": references, "literals": literals,
    }


def architecture_inventory(path):
    def entity(match):
        name = match[1]
        if name is None or name in {"amp", "lt", "gt", "quot", "apos"}:
            return match[0]
        value = html.entities.html5.get(name + ";")
        if value is None:
            raise ValueError(f"Unknown entity &{name}; in {path}")
        return "".join(f"&#{ord(character)};" for character in value)

    raw = re.sub(
        r"<!\[CDATA\[.*?\]\]>|&([A-Za-z][A-Za-z0-9]+);", entity,
        path.read_text(encoding="utf-8"), flags=re.S,
    )
    try:
        root = ET.fromstring(f"<root {NAMESPACES}>{raw}</root>")
    except ET.ParseError as error:
        raise ValueError(f"Cannot inventory FA HTML {path}: {error}") from error
    table = root.find("./div/table")
    if table is None:
        raise ValueError(f"No top-level FA component table in {path}")
    rows = table.findall("./tbody/tr") + table.findall("./tr")
    headers = [element_text(cell).strip() for cell in rows[0].findall("th")] if rows else []
    if headers != ["#", "Component", "FF?", "Description"]:
        raise ValueError(f"Cannot identify the FA component table in {path}")
    points = {}
    for row in rows:
        cells = row.findall("td")
        if not cells:
            continue
        if len(cells) != 4:
            raise ValueError(f"FA row must have four cells in {path}")
        identifier = "#" + element_text(cells[0]).strip()
        if not re.fullmatch(r"#[1-9][0-9]*[a-z]?", identifier) or identifier in points:
            raise ValueError(f"Invalid or duplicate FA row {identifier} in {path}")
        component = point_content([cells[1]])
        flag = element_text(cells[2]).strip()
        sections = []
        preamble = []
        current = None
        for block in cells[3]:
            heading = re.match(r"^([A-Z])[).:]\s*", element_text(block).strip())
            if heading and block.tag in {"p", "h1", "h2", "h3", "h4", "h5", "h6", "strong", "u"}:
                subsection = identifier + heading[1]
                if any(section["id"] == subsection for section in sections):
                    raise ValueError(f"Duplicate FA subsection {subsection} in {path}")
                current = {
                    "id": subsection,
                    "title": re.sub(r"\s+", " ", element_text(block)).strip(), "blocks": [],
                }
                sections.append(current)
            elif block.tag == "div" and any(
                node.tag in {"p", "h1", "h2", "h3", "h4", "h5", "h6", "strong", "u"}
                and re.match(r"^[A-Z][).:]\s*", element_text(node).strip())
                for node in block.iter()
            ):
                raise ValueError(f"Nested FA headings in {identifier} cannot be inventoried unambiguously: {path}")
            (current["blocks"] if current else preamble).append(block)
        row_content = point_content([cells[3]])
        points[identifier] = {
            "id": identifier, "parent": None, "title": component["text"],
            **row_content,
            "own": {
                "component": component, "feature_flag": flag,
                "preamble": {
                    **point_content(preamble),
                    "text": re.sub(r"\s+", " ", (cells[3].text or "") + " "
                                   + point_content(preamble)["text"]).strip(),
                },
            },
            "sections": [section["id"] for section in sections],
            "html": ET.tostring(row, encoding="unicode"),
        }
        for section in sections:
            points[section["id"]] = {
                "id": section["id"], "parent": identifier, "title": section["title"],
                **point_content(section["blocks"]),
                "html": "".join(ET.tostring(block, encoding="unicode")
                                for block in section["blocks"]),
            }
    if not points:
        raise ValueError(f"No numbered FA rows in {path}")
    return [points[key] for key in sorted(points, key=point_sort)]


def semantic_point(point):
    return {key: value for key, value in point.items() if key != "html"} if point else None


def point_comparisons(before, after, initial=False):
    old = {point["id"]: point for point in before}
    new = {point["id"]: point for point in after}
    results = []
    for identifier in sorted(old.keys() | new.keys(), key=point_sort):
        previous, current = old.get(identifier), new.get(identifier)
        if initial:
            status = "initial"
        elif previous is None:
            status = "added"
        elif current is None:
            status = "removed"
        else:
            status = "unchanged" if semantic_point(previous) == semantic_point(current) else "changed"
        kind, note = ("none", "Unchanged.") if status == "unchanged" else ("pending", "")
        if status == "changed" and current["parent"] is None:
            old_sections, new_sections = previous["sections"], current["sections"]
            if previous["own"] == current["own"] and (
                old_sections == new_sections or set(old_sections) != set(new_sections)
            ):
                kind = "roll-up"
                note = "Subsection changes; row metadata unchanged."
        results.append({
            "id": identifier, "status": status, "kind": kind,
            "before": "", "after": "", "note": note, "related": [],
        })
    for point in results:
        if point["kind"] == "roll-up":
            children = [
                f"{child['id']} {child['status']}" for child in results
                if (old.get(child["id"]) or new[child["id"]])["parent"] == point["id"]
            ]
            point["note"] = "; ".join(children) + ". Row metadata unchanged."
    return results


def empty_changes(number, summary):
    return {
        "schema_version": 1, "status": "pending", "summary": summary,
        "baseline": {
            "kind": "initial" if number == 1 else "version",
            "path": None if number == 1 else f"v{number - 1}",
            "label": "Approved initial assessment" if number == 1 else f"v{number - 1}",
        },
        "categories": {
            key: {"status": "pending", "summary": "Pending review.", "items": []}
            for key in CATEGORIES
        },
        "fa": {"baseline": None, "current": None, "points": []},
        "artifact_changes": [], "corrections": [],
    }


def change_path(feature, number):
    return inside(feature, f"v{number}/ai/changes.json")


def baseline_path(feature, state, number, baseline):
    kind, path = baseline["kind"], baseline["path"]
    require_text(baseline["label"], "Comparison baseline label")
    if kind == "initial":
        if number != 1 or path is not None:
            raise ValueError("Only v1 without a captured FA can use an initial baseline")
        return None
    if kind == "version":
        expected = f"v{number - 1}/{state['feature_key']}-architecture.html"
        if number <= 1 or path != expected:
            raise ValueError(f"The FA version baseline must be {expected}")
    elif kind == "published":
        source_root = technical(inside(feature, f"v{number}"), state) / "sources"
        candidate = inside(feature, path)
        if source_root.resolve() not in candidate.resolve().parents:
            raise ValueError("A published FA baseline must be in the version's approved sources")
    else:
        raise ValueError(f"Unknown comparison baseline kind: {kind!r}")
    return inside(feature, path)


def compare_version(feature, state, baseline=None, baseline_label=None):
    require_phase(state, "draft")
    if state["schema_version"] != 2:
        raise ValueError("Legacy features retain their layout; use reading-view for a comparison export")
    if baseline is None and baseline_label is not None:
        raise ValueError("--baseline-label requires an explicitly selected --baseline")
    verify_ready_versions(feature, state)
    number = state["latest_version"]
    path = change_path(feature, number)
    record = read_changes(path)
    old_baseline = dict(record["baseline"])
    if baseline is not None:
        require_text(baseline_label, "Published FA baseline label")
        record["baseline"] = {"kind": "published", "path": baseline, "label": baseline_label}
    elif record["baseline"]["kind"] == "version":
        record["baseline"]["path"] = f"v{number - 1}/{state['feature_key']}-architecture.html"
    previous_path = baseline_path(feature, state, number, record["baseline"])
    before = architecture_inventory(previous_path) if previous_path else []
    after = architecture_inventory(inside(feature, f"v{number}/{state['feature_key']}-architecture.html"))
    old_fa = record["fa"]
    points = point_comparisons(before, after, previous_path is None)
    previous_points = {point["id"]: point for point in old_fa["points"]}
    old_before = {point["id"]: point for point in old_fa["baseline"] or []}
    old_after = {point["id"]: point for point in old_fa["current"] or []}
    for index, point in enumerate(points):
        identifier = point["id"]
        if (
            identifier in previous_points
            and old_before.get(identifier) == next((p for p in before if p["id"] == identifier), None)
            and old_after.get(identifier) == next((p for p in after if p["id"] == identifier), None)
        ):
            points[index] = previous_points[identifier]
    if old_baseline != record["baseline"] or old_fa["baseline"] != before or old_fa["current"] != after:
        record["status"] = "pending"
    record["fa"] = {"baseline": before, "current": after, "points": points}
    write_atomic(path, json_text(record))
    sync_changes(feature, state)
    return path


def validate_changes(feature, state, number, record, complete=False):
    if record["schema_version"] != 1 or record["status"] not in {"pending", "complete"}:
        raise ValueError("Unrecognized change-record format or status")
    require_text(record["summary"], "Change summary")
    if complete and record["status"] != "complete":
        raise ValueError("Complete ai/changes.json before marking the version ready")
    checked = complete or record["status"] == "complete"
    for key in CATEGORIES:
        category = record["categories"][key]
        if category["status"] not in {"pending", "unchanged", "changed", "not-applicable"}:
            raise ValueError(f"Invalid change category status: {key}")
        require_text(category["summary"], f"{key} summary")
        if not isinstance(category["items"], list):
            raise ValueError(f"{key} items must be a list")
        if checked and category["status"] == "pending":
            raise ValueError(f"Resolve the pending {key} change category")
        if category["status"] == "changed" and not category["items"]:
            raise ValueError(f"Changed {key} must name the affected items")
        identifiers = set()
        for item in category["items"]:
            require_text(item["id"], f"{key} item ID")
            if item["id"] in identifiers:
                raise ValueError(f"Duplicate {key} item: {item['id']}")
            identifiers.add(item["id"])
            if item["status"] not in {
                "added", "changed", "removed", "answered", "reopened", "deferred",
                "withdrawn", "superseded", "unchanged", "pending",
            }:
                raise ValueError(f"Invalid {key} item status: {item['status']}")
            for field in ("before", "after", "note"):
                if not isinstance(item[field], str):
                    raise ValueError(f"{key} item {field} must be text")
            if checked and (item["status"] == "pending" or not any(
                item[field].strip() for field in ("before", "after", "note")
            )):
                raise ValueError(f"Complete the change detail for {item['id']}")
            if category["status"] in {"unchanged", "not-applicable"} and item["status"] != "unchanged":
                raise ValueError(f"{key} summary contradicts item {item['id']}")
    previous_path = baseline_path(feature, state, number, record["baseline"])
    fa = record["fa"]
    if fa["baseline"] is None or fa["current"] is None:
        if checked:
            raise ValueError("Capture the complete FA comparison with compare")
        return
    before = architecture_inventory(previous_path) if previous_path else []
    after = architecture_inventory(inside(feature, f"v{number}/{state['feature_key']}-architecture.html"))
    if fa["baseline"] != before or fa["current"] != after:
        raise ValueError("FA inventory is stale or incomplete; run compare on the actual HTML")
    expected = {point["id"]: point for point in point_comparisons(before, after, previous_path is None)}
    points = fa["points"]
    if len(points) != len(expected) or {point["id"] for point in points} != set(expected):
        raise ValueError("FA comparison must cover every row and subsection exactly once")
    formatting_exceptions = set()
    for item in record["artifact_changes"]:
        require_text(item["summary"], "Artifact change summary")
        if not isinstance(item["points"], list) or not isinstance(item["authorization"], str):
            raise ValueError("Artifact changes need point IDs and authorization text")
        if set(item["points"]) - set(expected):
            raise ValueError("Artifact change names an unknown FA point")
        if item["authorization"].strip():
            formatting_exceptions.update(item["points"])
    old = {point["id"]: point for point in before}
    new = {point["id"]: point for point in after}
    for point in points:
        identifier = point["id"]
        if point["status"] not in POINT_STATUSES:
            raise ValueError(f"Invalid FA point status: {identifier}")
        if point["status"] != "pending" and point["status"] != expected[identifier]["status"]:
            raise ValueError(f"FA status contradicts actual content/row roll-up: {identifier}")
        if not isinstance(point["related"], list) or any(
            not isinstance(value, str) or not value.strip() for value in point["related"]
        ):
            raise ValueError(f"Related AK/D/B IDs must be text: {identifier}")
        for field in ("before", "after", "note"):
            if not isinstance(point[field], str):
                raise ValueError(f"FA {field} must be text: {identifier}")
        if not checked:
            continue
        status, kind = point["status"], point["kind"]
        if status == "pending" or kind == "pending":
            raise ValueError(f"Complete the pending FA comparison: {identifier}")
        if status == "changed":
            if kind == "roll-up" and expected[identifier]["kind"] == "roll-up":
                require_text(point["note"], f"{identifier} row roll-up")
            elif kind in {"substantive", "wording"}:
                require_text(point["before"], f"{identifier} before")
                require_text(point["after"], f"{identifier} after")
            else:
                raise ValueError(f"Classify {identifier} as substantive or wording, not {kind!r}")
        elif status in {"added", "initial"}:
            if kind != status:
                raise ValueError(f"Use kind {status!r} for {identifier}")
            require_text(point["after"], f"{identifier} after")
        elif status == "removed":
            if kind != "removed":
                raise ValueError(f"Use kind 'removed' for {identifier}")
            require_text(point["before"], f"{identifier} before")
        elif kind != "none":
            raise ValueError(f"An unchanged FA point must use kind 'none': {identifier}")
        if status == "unchanged" and old[identifier]["html"] != new[identifier]["html"]:
            if identifier not in formatting_exceptions:
                raise ValueError(f"Record explicit authorization for formatting-only changes to {identifier}")
    corrections = state["versions"][number - 1].get("corrections", [])
    if len(record["corrections"]) != len(corrections):
        raise ValueError("Change record must account for every authorized in-place correction")
    for correction in record["corrections"]:
        if checked:
            require_text(correction["summary"], "In-place correction summary")
        if set(correction["points"]) - set(expected):
            raise ValueError("In-place correction names an unknown FA point")
        if not isinstance(correction["artifacts"], list):
            raise ValueError("In-place correction artifacts must be a list")


def baseline_label(record, state):
    baseline = record["baseline"]
    if baseline["kind"] == "version":
        previous = state["versions"][int(baseline["path"].split("/")[0][1:]) - 1]
        return f"v{previous['number']} ({previous['status']})"
    return baseline["label"]


def fa_lists(record):
    if record["fa"]["current"] is None:
        return ["- **FA comparison:** Pending; complete row/subsection inventory not captured."]
    return [
        f"- **FA {status}:** "
        + (", ".join(point["id"] for point in record["fa"]["points"] if point["status"] == status) or "None.")
        for status in POINT_STATUSES
        if status != "pending" or any(p["status"] == "pending" for p in record["fa"]["points"])
    ]


def history_entry(version, state, record, prefix=""):
    number = version["number"]
    lines = [
        f"## [v{number}]({prefix}v{number}/) - {version_status(version)}",
        "", f"Compared with {baseline_label(record, state)}.", "", record["summary"], "",
    ]
    if record["status"] != "complete":
        lines += ["**Change comparison: Pending review.**", ""]
    lines.extend(f"- **{title}:** {record['categories'][key]['summary']}" for key, title in CATEGORIES.items())
    lines.extend(fa_lists(record))
    for index, correction in enumerate(record["corrections"], 1):
        lines.append(f"- **Correction {index}:** {correction['summary'] or 'Pending detail.'}")
    artifact = (
        f"[Architecture HTML]({prefix}v{number}/{state['feature_key']}-architecture.html)"
        if version["status"] == "Approved"
        else f"[Architecture preview]({prefix}v{number}/{state['feature_key']}-architecture.png)"
    )
    lines += ["", f"[Detailed changes]({prefix}v{number}/changes.md) | {artifact}", ""]
    return "\n".join(lines)


def detail_text(state, number, record):
    lines = [
        f"# {state['feature_key']} - Changes in v{number}", "",
        f"Compared with {baseline_label(record, state)}.", "", record["summary"], "",
    ]
    if record["status"] != "complete":
        lines += ["**Change comparison: Pending review.**", ""]
    lines += ["## FA points", ""]
    if record["fa"]["current"] is None:
        lines += ["Full row/subsection comparison pending.", ""]
    lines += ["| FA point | Status | Before -> after / note | Related AKs / D / B |",
              "|---|---|---|---|"]
    for point in record["fa"]["points"]:
        change = change_description(point)
        lines.append("| " + " | ".join(markdown(value) for value in (
            point["id"], point["status"].title()
            + (f" ({point['kind']})" if point["kind"] in {"wording", "substantive"} else ""),
            change, ", ".join(point["related"]) or "-",
        )) + " |")
    for key, title in CATEGORIES.items():
        category = record["categories"][key]
        lines += ["", f"## {title}", "", category["summary"]]
        if category["items"]:
            lines += ["", "| ID | Status | Before -> after / note |", "|---|---|---|"]
            for item in category["items"]:
                lines.append("| " + " | ".join(markdown(value) for value in (
                    item["id"], item["status"].title(), change_description(item),
                )) + " |")
    if record["artifact_changes"]:
        lines += ["", "## Artifact / publication changes", ""]
        lines.extend("- " + item["summary"] for item in record["artifact_changes"])
    if record["corrections"]:
        lines += ["", "## In-place corrections", ""]
        for index, correction in enumerate(record["corrections"], 1):
            affected = ", ".join(correction["points"] + correction["artifacts"])
            lines.append(f"{index}. {correction['summary'] or 'Pending detail.'}"
                         + (f" ({affected})" if affected else ""))
    return "\n".join(lines) + "\n"


def change_description(item):
    before, after = item["before"].strip(), item["after"].strip()
    description = f"{before or '(none)'} -> {after or '(none)'}" if before or after else ""
    return " ".join(part for part in (description, item["note"].strip()) if part) or "Pending detail."


def sync_changes(feature, state, complete=False):
    require_phase(state, "draft")
    if state["schema_version"] != 2:
        raise ValueError("Legacy change files stay manual; use reading-view for a compact export")
    verify_ready_versions(feature, state)
    number = state["latest_version"]
    record = read_changes(change_path(feature, number))
    validate_changes(feature, state, number, record, complete)
    write_atomic(inside(feature, f"v{number}/changes.md"), detail_text(state, number, record))
    save_state(feature, state)


def version_status(version):
    return "Approved (diagram deferred)" if version["status"] == "Approved" else version["status"]


def history_text(feature, state):
    path = feature / "versions.md"
    text = path.read_text(encoding="utf-8")
    if state["schema_version"] == 2:
        content = "\n".join(
            history_entry(version, state, read_changes(change_path(feature, version["number"])))
            for version in reversed(state["versions"])
        ) or "No architecture version yet."
        return replace_marked(text, START, END, content, "versions.md history")
    rows = [
        "| Version | Created | Input snapshot | Changes | Approval | Status |",
        "|---|---|---|---|---|---|",
    ]
    for version in state["versions"]:
        number = version["number"]
        changes = version["changes"]
        for index, correction in enumerate(version.get("corrections", []), 1):
            changes += f"\nIn-place correction {index}: {correction['authorization']}"
        values = (
            f"[v{number}](v{number}/)",
            version["created_at"],
            f"[{version['input_sha256'][:12]}](v{number}/sources/manifest.json)",
            changes,
            version["approval"],
            version_status(version),
        )
        rows.append("| " + " | ".join(markdown(value) for value in values) + " |")
    return replace_marked(text, START, END, "\n".join(rows), "versions.md history")


def save_state(feature, state):
    history = history_text(feature, state)
    readme = None
    if state["schema_version"] == 2:
        status = (
            f"**Stage:** {state['phase'].title()} | "
            f"[Active assessment]({state['review_dir']}/assessment.md)\n\n"
            "Local Ready means validated, not published to Confluence."
        )
        if state["versions"]:
            latest = state["versions"][-1]
            status += f"\n\nLatest: [v{latest['number']}](v{latest['number']}/) - {version_status(latest)}."
        readme = replace_marked(
            (feature / "README.md").read_text(encoding="utf-8"),
            STATUS_START, STATUS_END, status, "README.md status",
        )
    write_atomic(technical(feature, state) / "state.json", json_text(state))
    write_atomic(feature / "versions.md", history)
    if readme is not None:
        write_atomic(feature / "README.md", readme)


def load_feature(repo, key):
    feature = inside(repo / "feature-work", key)
    candidates = [inside(feature, "state.json"), inside(feature, "ai/state.json")]
    existing = [path for path in candidates if path.exists()]
    if len(existing) != 1:
        raise ValueError("Feature must have exactly one state.json (legacy root or ai/)")
    state = read_json(existing[0])
    if (
        state["schema_version"] not in (1, 2) or state["feature_key"] != key
        or existing[0] != technical(feature, state) / "state.json"
    ):
        raise ValueError("Unrecognized or mismatched feature state")
    history_text(feature, state)
    return feature, state


def require_phase(state, *allowed):
    if state["phase"] not in allowed:
        raise ValueError(f"Cannot perform this action in phase {state['phase']!r}; expected {allowed}")


def captured_review(feature, state):
    review = inside(feature, state["review_dir"])
    assessment = (review / "assessment.md").read_text(encoding="utf-8")
    if not assessment.strip() or "<!-- assessment-pending -->" in assessment:
        raise ValueError("Complete the assessment before recording approval")
    records = technical(review, state)
    if state["schema_version"] == 2:
        analysis = (records / "analysis.md").read_text(encoding="utf-8")
        if not analysis.strip() or "<!-- analysis-pending -->" in analysis:
            raise ValueError("Complete ai/analysis.md before recording approval")
    manifest = read_json(records / "sources" / "manifest.json")
    if manifest["status"] not in ("complete", "partial") or not manifest["captured_at"]:
        raise ValueError("Capture sources and complete the source manifest before approval")
    if not any(label != "manifest.json" for label, _ in directory_files(records / "sources")):
        raise ValueError("The review contains no captured source content")
    return review


def init_feature(repo, key, url):
    if not url.startswith(("https://", "http://")):
        raise ValueError("Provide the actual Confluence feature-page URL")
    feature = inside(repo / "feature-work", key)
    if feature.exists():
        raise ValueError(f"{key} already exists; resume it without overwriting")
    sources = feature / "initial" / "ai" / "sources"
    sources.mkdir(parents=True)
    (feature / "ai").mkdir()
    (feature / "README.md").write_text(render_template(
        "feature-readme.md", feature_key=key, feature_url=url,
    ), encoding="utf-8")
    (feature / "ai" / "README.md").write_text(render_template(
        "ai-readme.md", feature_key=key,
    ), encoding="utf-8")
    (feature / "initial" / "assessment.md").write_text(render_template(
        "assessment.md", feature_key=key, assessment_title="Initial assessment",
    ), encoding="utf-8")
    (feature / "initial" / "ai" / "analysis.md").write_text(render_template(
        "analysis.md", feature_key=key, assessment_title="Initial assessment",
    ), encoding="utf-8")
    (feature / "decisions.md").write_text(
        render_template("decisions.md", feature_key=key), encoding="utf-8",
    )
    (sources / "manifest.json").write_text(json.dumps({
        "feature_url": url, "captured_at": None, "status": "pending",
        "pages": [], "attachments": [], "repositories": [],
        "additional_context": [], "missing": [],
    }, indent=2) + "\n", encoding="utf-8")
    (feature / "versions.md").write_text(
        f"# {key} - Architecture versions\n\n{START}\n{END}\n\n"
        "## Notes\n\nLocal versions are independent of Confluence attachment revisions.\n",
        encoding="utf-8",
    )
    save_state(feature, {
        "schema_version": 2, "feature_key": key, "feature_url": url,
        "phase": "initial", "latest_version": 0, "review_dir": "initial",
        "approval": None, "versions": [],
    })
    return feature


def verify_ready_versions(feature, state):
    for version in state["versions"]:
        if version["status"] in {"Ready", "Approved"}:
            snapshot = inside(feature, f"v{version['number']}")
            actual = digest_files(directory_files(snapshot))
            if actual != version["snapshot_sha256"]:
                raise ValueError(
                    f"{version['status']} v{version['number']} has changed; inspect its Git diff "
                    "and establish the intended baseline without automatic restoration"
                )


def start_review(feature, state, supersede_draft=False):
    require_phase(state, "ready", "version-approved", "draft")
    if state["phase"] == "draft" and not supersede_draft:
        raise ValueError("Finish the draft or explicitly use review --supersede-draft after user agreement")
    verify_ready_versions(feature, state)
    number = state["latest_version"] + 1
    review = inside(feature, f"reviews/v{number}")
    review.mkdir(parents=True)
    previous = inside(
        feature, state["review_dir"] if state["phase"] == "draft" else f"v{state['latest_version']}",
    )
    records = technical(review, state)
    shutil.copytree(technical(previous, state) / "sources", records / "sources")
    manifest_path = records / "sources" / "manifest.json"
    manifest = read_json(manifest_path)
    manifest.update(status="pending", captured_at=None)
    write_atomic(manifest_path, json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    (review / "assessment.md").write_text(render_template(
        assessment_template(state), feature_key=state["feature_key"],
        assessment_title=f"Impact assessment for v{number}",
    ), encoding="utf-8")
    if state["schema_version"] == 2:
        (records / "analysis.md").write_text(render_template(
            "analysis.md", feature_key=state["feature_key"],
            assessment_title=f"Impact assessment for v{number}",
        ), encoding="utf-8")
    if state["phase"] == "draft":
        state["versions"][-1]["status"] = "Superseded Draft"
    state.update(
        phase="review", review_dir=f"reviews/v{number}", approval=None,
        review_seed_sha256=digest_files(directory_files(review)),
    )
    save_state(feature, state)
    return review


def approve(feature, state, note):
    require_phase(state, "initial", "review", "approved")
    if not note.strip():
        raise ValueError("Record the actual user's approval, not an empty note")
    review = captured_review(feature, state)
    state.update(phase="approved", approval={
        "note": note, "recorded_at": timestamp(),
        "input_sha256": input_digest(review, feature / "decisions.md", state),
    })
    save_state(feature, state)


def correct_version(feature, state, note, update_decisions=False, adopt_current_snapshot=None):
    require_phase(state, "ready", "version-approved", "review")
    if not note.strip():
        raise ValueError("Record the explicit user's authorization for an in-place correction")
    version = state["versions"][-1]
    if version["status"] not in {"Ready", "Approved"}:
        raise ValueError("Only the latest Ready or Approved version can be corrected in place")
    if version["status"] == "Approved" and update_decisions:
        raise ValueError("Diagram-deferred output corrections must preserve approved inputs and decisions")
    snapshot = inside(feature, f"v{version['number']}")
    if adopt_current_snapshot is None:
        verify_ready_versions(feature, state)
    else:
        if not re.fullmatch(r"[a-f0-9]{64}", adopt_current_snapshot):
            raise ValueError("Adoption requires the exact current snapshot SHA-256")
        verify_ready_versions(feature, {**state, "versions": state["versions"][:-1]})
        if digest_files(directory_files(snapshot)) != adopt_current_snapshot:
            raise ValueError("The current snapshot changed; inspect it again before adoption")
    expected = version["input_sha256"]
    if (
        input_digest(snapshot, snapshot / "decisions.md", state) != expected
        or input_digest(snapshot, feature / "decisions.md", state) != expected
    ):
        raise ValueError("Approved inputs changed; use a new review and version")
    pending = None
    if state["phase"] == "review":
        pending = inside(feature, state["review_dir"])
        number = state["latest_version"] + 1
        if pending != inside(feature, f"reviews/v{number}"):
            raise ValueError("The pending review cannot be discarded automatically")
        if "review_seed_sha256" in state:
            untouched = digest_files(directory_files(pending)) == state["review_seed_sha256"]
        else:
            previous = dict(directory_files(snapshot / "sources"))
            actual = dict(directory_files(pending))
            expected_names = {"assessment.md", *("sources/" + name for name in previous)}
            assessment = render_template(
                assessment_template(state), feature_key=state["feature_key"],
                assessment_title=f"Impact assessment for v{number}",
            )
            manifest = read_json(snapshot / "sources/manifest.json")
            manifest.update(status="pending", captured_at=None)
            untouched = (
                set(actual) == expected_names
                and actual["assessment.md"].read_text(encoding="utf-8") == assessment
                and read_json(actual["sources/manifest.json"]) == manifest
                and all(
                    actual["sources/" + name].read_bytes() == path.read_bytes()
                    for name, path in previous.items() if name != "manifest.json"
                )
            )
        if not untouched:
            raise ValueError("The pending review has changes; preserve and resolve them first")
    correction = {
        "started_at": timestamp(), "authorization": note,
        "previous_snapshot_sha256": version["snapshot_sha256"],
        "previous_status": version["status"], "status": "Draft",
    }
    if adopt_current_snapshot is not None:
        correction["adopted_snapshot_sha256"] = adopt_current_snapshot
    if update_decisions:
        correction.update(
            update_decisions=True, previous_input_sha256=expected,
            non_decision_input_sha256=non_decision_input_digest(snapshot, state),
        )
    if pending is not None:
        shutil.rmtree(pending)
    version.setdefault("corrections", []).append(correction)
    if state["schema_version"] == 2:
        record_path = change_path(feature, version["number"])
        record = read_changes(record_path)
        record["status"] = "pending"
        record["corrections"].append({"summary": "", "points": [], "artifacts": []})
        write_atomic(record_path, json_text(record))
    version["status"] = "Draft"
    kind = "in-place correction (including decisions.md)" if update_decisions else "output-only correction"
    state.update(phase="draft", review_dir=f"v{version['number']}", approval={
        "note": f"Explicit {kind}: {note}",
        "recorded_at": correction["started_at"], "input_sha256": expected,
    })
    save_state(feature, state)
    return snapshot


def new_version(feature, state, changes):
    require_phase(state, "approved")
    if not changes.strip():
        raise ValueError("Provide a scope/change summary")
    review = captured_review(feature, state)
    digest = input_digest(review, feature / "decisions.md", state)
    if digest != state["approval"]["input_sha256"]:
        raise ValueError("Inputs or decisions changed after approval; obtain renewed user approval")
    verify_ready_versions(feature, state)
    number = state["latest_version"] + 1
    destination = inside(feature, f"v{number}")
    destination.mkdir()
    records = technical(destination, state)
    shutil.copytree(technical(review, state) / "sources", records / "sources")
    if state["schema_version"] == 2:
        shutil.copy2(technical(review, state) / "analysis.md", records / "analysis.md")
    shutil.copy2(review / "assessment.md", destination / "assessment.md")
    shutil.copy2(feature / "decisions.md", destination / "decisions.md")
    (destination / "documentation-updates.md").write_text(render_template(
        "documentation-updates.md", feature_key=state["feature_key"], version=number,
    ), encoding="utf-8")
    if state["schema_version"] == 2:
        record = empty_changes(number, changes)
        if number > 1:
            record["baseline"]["path"] += f"/{state['feature_key']}-architecture.html"
        (records / "changes.json").write_text(json_text(record), encoding="utf-8")
        (destination / "changes.md").write_text(detail_text(state, number, record), encoding="utf-8")
    else:
        (destination / "changes.md").write_text(
            f"# {state['feature_key']} - Changes in v{number}\n\n{changes}\n\n"
            "## Affected AKs, decisions and architecture sections\n\n"
            "<!-- changes-pending -->\n",
            encoding="utf-8",
        )
    state["versions"].append({
        "number": number, "created_at": timestamp(), "changes": changes,
        "input_sha256": digest, "approval": state["approval"]["note"], "status": "Draft",
    })
    state.update(phase="draft", latest_version=number)
    save_state(feature, state)
    return destination


def approve_version(repo, feature, state, note, defer_diagram=False, diagram_from=None):
    require_phase(state, "draft")
    if not defer_diagram or not note.strip():
        raise ValueError("Record explicit user approval and --defer-diagram; this is not Ready validation")
    verify_ready_versions(feature, state)
    version = inside(feature, f"v{state['latest_version']}")
    current = state["versions"][-1]
    corrections = current.get("corrections", [])
    active_correction = corrections[-1] if corrections and corrections[-1]["status"] == "Draft" else None
    if active_correction and (
        active_correction.get("previous_status") != "Approved"
        or active_correction.get("update_decisions")
    ):
        raise ValueError("In-place corrections must complete normal Ready validation")
    expected = state["approval"]["input_sha256"]
    if (
        input_digest(version, version / "decisions.md", state) != expected
        or input_digest(captured_review(feature, state), feature / "decisions.md", state) != expected
    ):
        raise ValueError("Approved inputs changed during drafting; stop and resolve the review baseline")
    key = state["feature_key"]
    html = version / f"{key}-architecture.html"
    for path in (html, version / "documentation-updates.md", version / "changes.md"):
        if path.is_symlink() or not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"Required version artifact is missing, empty or a symlink: {path.name}")
    pending_markers = [("documentation-updates.md", "<!-- documentation-pending -->")]
    if state["schema_version"] == 1:
        pending_markers.append(("changes.md", "<!-- changes-pending -->"))
    for name, marker in pending_markers:
        if marker in (version / name).read_text(encoding="utf-8"):
            raise ValueError(f"Complete {name} before approving the version")
    if state["schema_version"] == 2:
        record = read_changes(change_path(feature, state["latest_version"]))
        validate_changes(feature, state, state["latest_version"], record, complete=True)

    source = None
    if diagram_from is not None:
        if not re.fullmatch(r"v[1-9][0-9]*", diagram_from) or int(diagram_from[1:]) > state["latest_version"]:
            raise ValueError("Diagram source must name an existing current or earlier version")
        drawio = inside(feature, f"{diagram_from}/{key}-architecture.drawio")
        if drawio.is_symlink() or not drawio.is_file() or drawio.stat().st_size == 0:
            raise ValueError("Referenced diagram source is missing, empty or a symlink")
        source = {
            "path": drawio.relative_to(feature).as_posix(),
            "sha256": hashlib.sha256(drawio.read_bytes()).hexdigest(),
            "status": "retained; diagram and preview validation deferred",
        }
    validator = repo / "skills/dazit-feature-architecture-html/scripts/validate_confluence_html.py"
    result = subprocess.run(
        [sys.executable, str(validator), str(html)], capture_output=True, text=True, check=False,
    )
    output = result.stdout + result.stderr
    if result.returncode or "WARNING" in output:
        raise ValueError(f"HTML validation failed; keep the version Draft:\n{output}")
    approval = {
        "note": note, "recorded_at": timestamp(), "input_sha256": expected,
        "html_sha256": hashlib.sha256(html.read_bytes()).hexdigest(),
        "diagram_deferred": True, "diagram_source": source,
    }
    records = technical(version, state)
    validation_path = records / "validation.md"
    previous = validation_path.read_text(encoding="utf-8") if validation_path.exists() else ""
    validation = (
        f"# {key} - Architecture approval of v{state['latest_version']}\n\n"
        "**Approved (diagram deferred)**, not a fully validated Ready bundle or Confluence publication.\n\n"
        f"Recorded: {approval['recorded_at']}\n\n"
        f"Approval: {note}\n\n## HTML validation\n\n```text\n{output.rstrip()}\n```\n\n"
        "Diagram, marker synchronization and preview validation remain explicitly deferred. "
        "No draw.io source or PNG is generated, copied or changed by this operation.\n"
    )
    if source:
        validation += f"\nRetained source: `{source['path']}` (SHA-256 `{source['sha256']}`).\n"
    if previous:
        validation += "\n## Earlier validation records\n\n" + previous
    if state["schema_version"] == 2:
        write_atomic(version / "changes.md", detail_text(state, state["latest_version"], record))
    write_atomic(records / "output-approval.json", json_text(approval))
    write_atomic(validation_path, validation)
    snapshot_sha256 = digest_files(directory_files(version))
    if active_correction:
        active_correction.update(
            status="Approved", completed_at=timestamp(), snapshot_sha256=snapshot_sha256,
        )
    current.update(
        status="Approved", snapshot_sha256=snapshot_sha256,
        output_approval=approval,
    )
    state["phase"] = "version-approved"
    save_state(feature, state)


def mark_ready(repo, feature, state, renderer, visual_review):
    require_phase(state, "draft")
    if not renderer.strip() or not visual_review.strip():
        raise ValueError("Record the actual local renderer and visual inspection notes")
    verify_ready_versions(feature, state)
    version = inside(feature, f"v{state['latest_version']}")
    current = state["versions"][-1]
    corrections = current.get("corrections", [])
    active_correction = corrections[-1] if corrections and corrections[-1]["status"] == "Draft" else None
    expected = state["approval"]["input_sha256"]
    if active_correction and active_correction.get("update_decisions"):
        review = captured_review(feature, state)
        locked = active_correction["non_decision_input_sha256"]
        if (
            non_decision_input_digest(version, state) != locked
            or non_decision_input_digest(review, state) != locked
            or (version / "decisions.md").read_bytes() != (feature / "decisions.md").read_bytes()
        ):
            raise ValueError(
                "Only synchronized decisions.md may change during --update-decisions; "
                "sources, analysis and assessment.md must stay unchanged"
            )
        expected = input_digest(version, version / "decisions.md", state)
    elif (
        input_digest(version, version / "decisions.md", state) != expected
        or input_digest(captured_review(feature, state), feature / "decisions.md", state) != expected
    ):
        raise ValueError("Approved inputs changed during drafting; stop and resolve the review baseline")
    key = state["feature_key"]
    drawio = version / f"{key}-architecture.drawio"
    html = version / f"{key}-architecture.html"
    png = version / f"{key}-architecture.png"
    for path in (drawio, html, png, version / "documentation-updates.md", version / "changes.md"):
        if path.is_symlink() or not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"Required version artifact is missing, empty or a symlink: {path.name}")
    if png.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Preview is not a PNG; render the actual current diagram")
    pending_markers = [("documentation-updates.md", "<!-- documentation-pending -->")]
    if state["schema_version"] == 1:
        pending_markers.append(("changes.md", "<!-- changes-pending -->"))
    for name, marker in pending_markers:
        if marker in (version / name).read_text(encoding="utf-8"):
            raise ValueError(f"Complete {name} before marking the version ready")
    if state["schema_version"] == 2:
        record = read_changes(change_path(feature, state["latest_version"]))
        validate_changes(feature, state, state["latest_version"], record, complete=True)

    checks = (
        (repo / "skills/dazit-feature-architecture-html/scripts/validate_confluence_html.py", html),
        (repo / "skills/dazit-architecture-drawio/scripts/validate_drawio.py", drawio),
        (repo / "skills/dazit-architecture-drawio/scripts/check_markers.py", drawio, html),
    )
    reports = []
    for check in checks:
        result = subprocess.run(
            [sys.executable, *map(str, check)], capture_output=True, text=True, check=False,
        )
        output = result.stdout + result.stderr
        if result.returncode or "WARNING" in output:
            raise ValueError(f"Validation failed; keep the version Draft:\n{output}")
        reports.append(f"### {check[0].name}\n\n```text\n{output.rstrip()}\n```\n")
    drawio_hash = hashlib.sha256(drawio.read_bytes()).hexdigest()
    png_hash = hashlib.sha256(png.read_bytes()).hexdigest()
    validation = (
        f"# {key} - Validation of v{state['latest_version']}\n\n"
        f"Reviewed: {timestamp()}\n\n## Automated checks\n\n" + "\n".join(reports)
        + f"\n## Recorded visual review\n\nRenderer: {renderer}\n\n{visual_review}\n\n"
        + f"Draw.io SHA-256: `{drawio_hash}`\n\nPNG SHA-256: `{png_hash}`\n\n"
        + "The renderer and inspection notes are a manual attestation, not an automated visual check.\n"
    )
    if state["schema_version"] == 2:
        write_atomic(version / "changes.md", detail_text(state, state["latest_version"], record))
    write_atomic(technical(version, state) / "validation.md", validation)
    snapshot_sha256 = digest_files(directory_files(version))
    if active_correction:
        active_correction.update(
            status="Ready", completed_at=timestamp(), snapshot_sha256=snapshot_sha256,
        )
        if active_correction.get("update_decisions"):
            active_correction["input_sha256"] = expected
            current["input_sha256"] = expected
            state["approval"]["input_sha256"] = expected
    current.update(
        status="Ready", snapshot_sha256=snapshot_sha256,
        renderer=renderer, visual_review=visual_review,
    )
    state["phase"] = "ready"
    save_state(feature, state)


def legacy_change_record(feature, state, version):
    number = version["number"]
    record = empty_changes(number, version["changes"])
    if number > 1:
        record["baseline"]["path"] += f"/{state['feature_key']}-architecture.html"
    previous = baseline_path(feature, state, number, record["baseline"])
    current = inside(feature, f"v{number}/{state['feature_key']}-architecture.html")
    try:
        before = architecture_inventory(previous) if previous else []
        after = architecture_inventory(current)
    except (OSError, ValueError) as error:
        record["comparison_error"] = str(error)
    else:
        record["fa"] = {
            "baseline": before, "current": after,
            "points": point_comparisons(before, after, previous is None),
        }
    return record


def legacy_decisions_text(feature, key):
    lines = [
        f"# {key} - Decisions and business answers", "",
        "[Authoritative decisions and full context](../decisions.md). "
        "The export copies recorded answers; it does not resolve or reinterpret them.", "",
        "| ID | Recorded decision / answer | Status |", "|---|---|---|",
    ]
    for line in (feature / "decisions.md").read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(cells) >= 4 and re.fullmatch(r"[DB][1-9][0-9]*", cells[0]):
            lines.append(f"| {cells[0]} | {cells[2]} | {cells[-1]} |")
    if len(lines) == 6:
        lines += ["", "No recognized decision table; use the authoritative document above."]
    return "\n".join(lines) + "\n"


def export_reading_view(feature, state):
    if state["schema_version"] != 1:
        raise ValueError("New-format features already have human reading files; reading-view is for legacy features")
    verify_ready_versions(feature, state)
    destination = inside(feature, "reading")
    source_files = [(label, path) for label, path in directory_files(feature)
                    if not label.startswith("reading/")]
    source_digest = digest_files(source_files)
    if destination.exists():
        manifest_path = inside(destination, "ai/manifest.json")
        if not manifest_path.is_file():
            raise ValueError("Existing reading folder is not a managed export; preserve it")
        manifest = read_json(manifest_path)
        actual = dict(directory_files(destination))
        if set(actual) != set(manifest["files"]) | {"ai/manifest.json"} or any(
            hashlib.sha256(actual[name].read_bytes()).hexdigest() != expected
            for name, expected in manifest["files"].items()
        ):
            raise ValueError("Reading view has manual edits or extra files; preserve them before regenerating")
        if manifest["source_sha256"] == source_digest:
            return destination
    records = [
        (version, legacy_change_record(feature, state, version))
        for version in reversed(state["versions"])
    ]
    history = [
        f"# {state['feature_key']} - Version changes (legacy reading view)", "",
        "Original version statuses are retained. The new comparison is pending "
        "human review; missing evidence is never treated as unchanged.", "",
    ]
    for version, record in records:
        history.append(history_entry(version, state, record, prefix="../"))
        if "comparison_error" in record:
            history.append("**Comparison blocked:** " + record["comparison_error"] + "\n")
    files = {
        "README.md": (
            f"# {state['feature_key']} - Reading view\n\n"
            "[Version changes](versions.md) | [Decisions](decisions.md) | "
            "[Original history](../versions.md)\n\n"
            f"Current stage: **{state['phase'].title()}**. "
            f"[Active assessment](../{state['review_dir']}/assessment.md).\n\n"
            "This optional derived view does not migrate or modify the original "
            "feature, approvals or Ready snapshots. Local Ready does not mean "
            "published, and does not verify a newly derived FA comparison.\n"
        ),
        "versions.md": "\n".join(history),
        "decisions.md": legacy_decisions_text(feature, state["feature_key"]),
    }
    for version, record in records:
        files[f"ai/v{version['number']}-changes.json"] = json_text(record)
    manifest = {
        "schema_version": 1, "captured_at": timestamp(), "source_sha256": source_digest,
        "versions": [
            {"number": version["number"], "status": version["status"],
             "snapshot_sha256": version.get("snapshot_sha256")}
            for version in state["versions"]
        ],
        "files": {
            name: hashlib.sha256(text.encode("utf-8")).hexdigest()
            for name, text in files.items()
        },
    }
    for name in [*files, "ai/manifest.json"]:
        inside(destination, name)
    for name, text in {**files, "ai/manifest.json": json_text(manifest)}.items():
        path = inside(destination, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        write_atomic(path, text)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", help="Source workspace; installed skills use workspace-root")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in (
        "init", "review", "approve", "approve-version", "correct", "new-version", "compare",
        "sync-changes", "ready", "reading-view",
    ):
        command = commands.add_parser(name)
        command.add_argument("feature", type=feature_key)
        if name == "init":
            command.add_argument("--url", required=True)
        elif name == "review":
            command.add_argument("--supersede-draft", action="store_true")
        elif name in ("approve", "correct"):
            command.add_argument("--note", required=True)
            if name == "correct":
                command.add_argument("--update-decisions", action="store_true")
                command.add_argument(
                    "--adopt-current-snapshot", metavar="SHA256",
                    help="Explicitly authorized adoption of edited outputs with this exact snapshot hash",
                )
        elif name == "approve-version":
            command.add_argument("--note", required=True)
            command.add_argument("--defer-diagram", action="store_true", required=True)
            command.add_argument("--diagram-from", help="Retained source version, e.g. v3; no artifacts are copied")
        elif name == "new-version":
            command.add_argument("--changes", required=True)
        elif name == "compare":
            command.add_argument("--baseline", help="Explicitly selected captured HTML, relative to the feature")
            command.add_argument("--baseline-label", help="Actual published revision/context")
        elif name == "ready":
            command.add_argument("--renderer", required=True)
            command.add_argument("--visual-review", required=True)
    args = parser.parse_args()
    try:
        repo = resolve_repo(args.repo)
        if args.command == "init":
            print(init_feature(repo, args.feature, args.url))
            return
        feature, state = load_feature(repo, args.feature)
        if args.command == "review":
            print(start_review(feature, state, args.supersede_draft))
        elif args.command == "approve":
            approve(feature, state, args.note)
            print(f"{args.feature}: approval recorded")
        elif args.command == "approve-version":
            approve_version(repo, feature, state, args.note, args.defer_diagram, args.diagram_from)
            print(f"{args.feature}: v{state['latest_version']} Approved (diagram deferred; not Ready or published)")
        elif args.command == "correct":
            print(correct_version(
                feature, state, args.note, args.update_decisions, args.adopt_current_snapshot,
            ))
        elif args.command == "new-version":
            print(new_version(feature, state, args.changes))
        elif args.command == "compare":
            print(compare_version(feature, state, args.baseline, args.baseline_label))
        elif args.command == "sync-changes":
            sync_changes(feature, state)
            print(f"{args.feature}: human change views synchronized")
        elif args.command == "reading-view":
            print(export_reading_view(feature, state))
        elif args.command == "ready":
            mark_ready(repo, feature, state, args.renderer, args.visual_review)
            print(f"{args.feature}: v{state['latest_version']} Ready (not published)")
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
