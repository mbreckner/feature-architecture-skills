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
  initial/
    assessment.md
    sources/                     # page snapshots, diagrams, attachments, context
  decisions.md                   # decisions and user confirmations
  versions.md                    # generated history table; manual notes preserved
  state.json                     # review/approval/version state
  reviews/v2/                    # later impact reviews and refreshed inputs
  v1/
    assessment.md                # approved assessment snapshot
    sources/
    decisions.md                 # approved decision snapshot
    DFEA-<number>-architecture.html
    DFEA-<number>-architecture.drawio
    DFEA-<number>-architecture.png
    documentation-updates.md
    changes.md
    validation.md
  v2/
    ...
```

See [`feature-work/README.md`](feature-work/README.md) for the purpose of each
file and what to do with it when publishing.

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
