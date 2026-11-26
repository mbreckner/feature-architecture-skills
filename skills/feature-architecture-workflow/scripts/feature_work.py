#!/usr/bin/env python3
"""Manage review gates and version history in prezius-feature-work-mb."""

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


SKILL = Path(__file__).resolve().parents[1]
START = "<!-- feature-work:versions:start -->"
END = "<!-- feature-work:versions:end -->"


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
    if candidate.is_symlink() or base.resolve() not in candidate.resolve().parents:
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
    files = []
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Source snapshots cannot contain symlinks: {path}")
        if path.is_file():
            files.append((path.relative_to(directory).as_posix(), path))
    return files


def non_decision_input_digest(review):
    return digest_files([
        ("assessment.md", review / "assessment.md"),
        *[("sources/" + label, path) for label, path in directory_files(review / "sources")],
    ])


def input_digest(review, decisions):
    return digest_files([
        ("assessment.md", review / "assessment.md"),
        ("decisions.md", decisions),
        *[("sources/" + label, path) for label, path in directory_files(review / "sources")],
    ])


def markdown(value):
    return str(value).replace("|", "\\|").replace("\n", "<br/>")


def history_text(feature, state):
    path = feature / "versions.md"
    text = path.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise ValueError("versions.md history markers are missing or changed; preserve manual edits")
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
            version["status"],
        )
        rows.append("| " + " | ".join(markdown(value) for value in values) + " |")
    return (
        text[:text.index(START) + len(START)] + "\n"
        + "\n".join(rows) + "\n" + text[text.index(END):]
    )


def save_state(feature, state):
    history = history_text(feature, state)
    write_atomic(feature / "state.json", json.dumps(state, indent=2, ensure_ascii=False) + "\n")
    write_atomic(feature / "versions.md", history)


def load_feature(repo, key):
    feature = inside(repo / "feature-work", key)
    state = json.loads((feature / "state.json").read_text(encoding="utf-8"))
    if state["schema_version"] != 1 or state["feature_key"] != key:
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
    manifest = json.loads((review / "sources" / "manifest.json").read_text(encoding="utf-8"))
    if manifest["status"] not in ("complete", "partial") or not manifest["captured_at"]:
        raise ValueError("Capture sources and complete the source manifest before approval")
    if not any(label != "manifest.json" for label, _ in directory_files(review / "sources")):
        raise ValueError("The review contains no captured source content")
    return review


def init_feature(repo, key, url):
    if not url.startswith(("https://", "http://")):
        raise ValueError("Provide the actual Confluence feature-page URL")
    feature = inside(repo / "feature-work", key)
    if feature.exists():
        raise ValueError(f"{key} already exists; resume it without overwriting")
    sources = feature / "initial" / "sources"
    sources.mkdir(parents=True)
    (feature / "initial" / "assessment.md").write_text(render_template(
        "assessment.md", feature_key=key, assessment_title="Initial assessment",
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
        "schema_version": 1, "feature_key": key, "feature_url": url,
        "phase": "initial", "latest_version": 0, "review_dir": "initial",
        "approval": None, "versions": [],
    })
    return feature


def verify_ready_versions(feature, state):
    for version in state["versions"]:
        if version["status"] == "Ready":
            snapshot = inside(feature, f"v{version['number']}")
            actual = digest_files(directory_files(snapshot))
            if actual != version["snapshot_sha256"]:
                raise ValueError(
                    f"Ready v{version['number']} has changed; inspect its Git diff "
                    "and establish the intended baseline without automatic restoration"
                )


def start_review(feature, state, supersede_draft=False):
    require_phase(state, "ready", "draft")
    if state["phase"] == "draft" and not supersede_draft:
        raise ValueError("Finish the draft or explicitly use review --supersede-draft after user agreement")
    verify_ready_versions(feature, state)
    number = state["latest_version"] + 1
    review = inside(feature, f"reviews/v{number}")
    review.mkdir(parents=True)
    previous = inside(
        feature, state["review_dir"] if state["phase"] == "draft" else f"v{state['latest_version']}",
    )
    shutil.copytree(previous / "sources", review / "sources")
    manifest_path = review / "sources" / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest.update(status="pending", captured_at=None)
    write_atomic(manifest_path, json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    (review / "assessment.md").write_text(render_template(
        "assessment.md", feature_key=state["feature_key"],
        assessment_title=f"Impact assessment for v{number}",
    ), encoding="utf-8")
    if state["phase"] == "draft":
        state["versions"][-1]["status"] = "Superseded Draft"
    state.update(phase="review", review_dir=f"reviews/v{number}", approval=None)
    save_state(feature, state)
    return review


def approve(feature, state, note):
    require_phase(state, "initial", "review", "approved")
    if not note.strip():
        raise ValueError("Record the actual user's approval, not an empty note")
    review = captured_review(feature, state)
    state.update(phase="approved", approval={
        "note": note, "recorded_at": timestamp(),
        "input_sha256": input_digest(review, feature / "decisions.md"),
    })
    save_state(feature, state)


def correct_version(feature, state, note, update_decisions=False):
    require_phase(state, "ready", "review")
    if not note.strip():
        raise ValueError("Record the explicit user's authorization for an in-place correction")
    verify_ready_versions(feature, state)
    version = state["versions"][-1]
    if version["status"] != "Ready":
        raise ValueError("Only the latest Ready version can be corrected in place")
    snapshot = inside(feature, f"v{version['number']}")
    expected = version["input_sha256"]
    if (
        input_digest(snapshot, snapshot / "decisions.md") != expected
        or input_digest(snapshot, feature / "decisions.md") != expected
    ):
        raise ValueError("Approved inputs changed; use a new review and version")
    pending = None
    if state["phase"] == "review":
        pending = inside(feature, state["review_dir"])
        number = state["latest_version"] + 1
        if pending != inside(feature, f"reviews/v{number}"):
            raise ValueError("The pending review cannot be discarded automatically")
        previous = dict(directory_files(snapshot / "sources"))
        actual = dict(directory_files(pending))
        expected_names = {"assessment.md", *("sources/" + name for name in previous)}
        assessment = render_template(
            "assessment.md", feature_key=state["feature_key"],
            assessment_title=f"Impact assessment for v{number}",
        )
        manifest = json.loads((snapshot / "sources/manifest.json").read_text(encoding="utf-8"))
        manifest.update(status="pending", captured_at=None)
        if (
            set(actual) != expected_names
            or actual["assessment.md"].read_text(encoding="utf-8") != assessment
            or json.loads(actual["sources/manifest.json"].read_text(encoding="utf-8")) != manifest
            or any(
                actual["sources/" + name].read_bytes() != path.read_bytes()
                for name, path in previous.items() if name != "manifest.json"
            )
        ):
            raise ValueError("The pending review has changes; preserve and resolve them first")
    correction = {
        "started_at": timestamp(), "authorization": note,
        "previous_snapshot_sha256": version["snapshot_sha256"], "status": "Draft",
    }
    if update_decisions:
        correction.update(
            update_decisions=True, previous_input_sha256=expected,
            non_decision_input_sha256=non_decision_input_digest(snapshot),
        )
    if pending is not None:
        shutil.rmtree(pending)
    version.setdefault("corrections", []).append(correction)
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
    digest = input_digest(review, feature / "decisions.md")
    if digest != state["approval"]["input_sha256"]:
        raise ValueError("Inputs or decisions changed after approval; obtain renewed user approval")
    verify_ready_versions(feature, state)
    number = state["latest_version"] + 1
    destination = inside(feature, f"v{number}")
    destination.mkdir()
    shutil.copytree(review / "sources", destination / "sources")
    shutil.copy2(review / "assessment.md", destination / "assessment.md")
    shutil.copy2(feature / "decisions.md", destination / "decisions.md")
    (destination / "documentation-updates.md").write_text(render_template(
        "documentation-updates.md", feature_key=state["feature_key"], version=number,
    ), encoding="utf-8")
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


def mark_ready(repo, feature, state, renderer, visual_review):
    require_phase(state, "draft")
    if not renderer.strip() or not visual_review.strip():
        raise ValueError("Record the actual local renderer and visual inspection notes")
    version = inside(feature, f"v{state['latest_version']}")
    current = state["versions"][-1]
    corrections = current.get("corrections", [])
    active_correction = corrections[-1] if corrections and corrections[-1]["status"] == "Draft" else None
    expected = state["approval"]["input_sha256"]
    if active_correction and active_correction.get("update_decisions"):
        review = captured_review(feature, state)
        locked = active_correction["non_decision_input_sha256"]
        if (
            non_decision_input_digest(version) != locked
            or non_decision_input_digest(review) != locked
            or (version / "decisions.md").read_bytes() != (feature / "decisions.md").read_bytes()
        ):
            raise ValueError(
                "Only synchronized decisions.md may change during --update-decisions; "
                "sources and assessment.md must stay unchanged"
            )
        expected = input_digest(version, version / "decisions.md")
    elif (
        input_digest(version, version / "decisions.md") != expected
        or input_digest(captured_review(feature, state), feature / "decisions.md") != expected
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
    for name, marker in (
        ("documentation-updates.md", "<!-- documentation-pending -->"),
        ("changes.md", "<!-- changes-pending -->"),
    ):
        if marker in (version / name).read_text(encoding="utf-8"):
            raise ValueError(f"Complete {name} before marking the version ready")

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
    write_atomic(version / "validation.md", validation)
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", help="Source workspace; installed skills use workspace-root")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "review", "approve", "correct", "new-version", "ready"):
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
        elif name == "new-version":
            command.add_argument("--changes", required=True)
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
        elif args.command == "correct":
            print(correct_version(feature, state, args.note, args.update_decisions))
        elif args.command == "new-version":
            print(new_version(feature, state, args.changes))
        else:
            mark_ready(repo, feature, state, args.renderer, args.visual_review)
            print(f"{args.feature}: v{state['latest_version']} Ready (not published)")
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
