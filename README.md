# prezius-feature-work-mb

Local, Git-tracked source for the Prezius feature architecture workflow. Feature
work stays in this repository; no remote is configured.

## History

The first commit and tag `original-skills` preserve the four original architecture
skills, the two reused agents and their eight domain-reference skills unchanged.
Subsequent commits contain the workflow changes.

```bash
git diff original-skills -- skills agents
```

## Copy to Copilot

Requires Python 3, with no third-party packages.

```bash
./copy-to-copilot.py --dry-run
./copy-to-copilot.py
```

The destination is `$COPILOT_HOME`, or `~/.copilot` when unset. An explicit
destination can be passed for another installation or a test:

```bash
./copy-to-copilot.py /path/to/copilot-home
```

The script copies all skill files and all agents (including the Haiku-based
`feature-source-collector` for mechanical source capture), reference assets
and validators. It overwrites matching files, refuses symlink destinations and
leaves unrelated installed files intact. It does not copy `feature-work`, user
settings, credentials or session data. An installed `workspace-root` pointer
keeps the workflow connected to this repository; copy again after moving it.
Run `/skills reload` in Copilot after copying. A new session can select the
reused agents through `/agent`.

## Use the workflow

Example initial request:

> Use feature-architecture-workflow for <Confluence feature URL>.
> Here is additional context: ...

The first response creates an initial assessment, not an architecture version:
short component overview, decisions with options and pros/cons, and separate
business questions. Discuss those items, then explicitly approve the direction
and request v1. Changed AKs trigger an impact review before v2, v3, and so on.

Architecture artifacts are English. Conversation follows your English or
German. The DFEA-4758 page is a description-style reference; its open points and
business scope are not copied into other features.

```text
feature-work/DFEA-<number>/
  README.md                      # human entry point: scope, stage, actions
  decisions.md                   # concise current decisions and business answers
  versions.md                    # central short change overviews; manual notes kept
  ai/
    README.md                    # AI resume order and evidence map
    state.json                   # workflow state, approval quotations, hashes
  initial/
    assessment.md                # compact human assessment
    ai/
      analysis.md                # detailed factual AK/code/decision evidence
      sources/                   # verbatim sources, diagrams, manifest
  reviews/v2/                    # same human/AI separation for impact reviews
  v1/
    assessment.md                # approved assessment snapshot
    decisions.md                 # approved decision snapshot
    DFEA-<number>-architecture.html
    DFEA-<number>-architecture.drawio
    DFEA-<number>-architecture.png
    documentation-updates.md
    changes.md                   # generated details, exact FA-point comparison
    ai/
      analysis.md
      sources/
      changes.json               # authoritative structured delta and FA inventories
      validation.md              # raw checks, hashes, visual-review records
      rendering.json             # when produced by the renderer
  v2/
    ...
```

See [`feature-work/README.md`](feature-work/README.md) for the purpose of each
file and what to do with it when publishing.

Human files retain concrete architecture scope, concise rationale, unanswered
questions and exact documentation actions. Exhaustive mappings/provenance and
technical reports live in visible `ai/` folders. Each central version entry names
changed **and unchanged** numbered FA rows and lettered subsections (`#1`, `#1E`),
alongside changed AKs, business answers and decisions. Version `changes.md` adds
short before/after detail; both views come from one `ai/changes.json` record.

After producing version HTML, use `compare`, complete the pending structured
record, then `sync-changes`; `ready` requires verified full FA-point coverage.
See the skill's
[`output contract`](skills/feature-architecture-workflow/references/output-layout.md).
Existing schema-1 features remain resumable in their original layout.
The explicit `reading-view <KEY>` command optionally exports compact reading
views without moving or changing their original files or Ready snapshots.

All sources and feature outputs are tracked; only Python caches and disposable
environment files are ignored. Review what you commit: never store credentials
or authentication headers in captured sources. The coordinator commits completed
intakes and ready versions locally, scoped to that feature, unless you ask to keep
them uncommitted. It never pushes, publishes Confluence updates, or edits
application/architecture repositories.

The workflow helper creates folders, records approval and maintains history.
It blocks unapproved versions, changed inputs after approval, overwriting
versions, and marking invalid outputs ready. It does not infer human approval
or perform the actual visual review:

```bash
python3 skills/feature-architecture-workflow/scripts/feature_work.py --help
```

Local version numbers are independent of Confluence page and attachment
revisions. The HTML is the content of the existing architecture cell, not a
replacement for the whole page.

## Checks

```bash
python3 scripts/run_tests.py
```

This runs the workflow/copy-script tests and the existing Confluence HTML
validator tests. Individual architecture versions also use the existing HTML,
draw.io and marker validators, plus an actual local render and visual review.
