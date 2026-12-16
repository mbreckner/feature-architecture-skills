# prezius-feature-work-mb

Copilot skills and workspace for **Prezius DFEA feature architectures**. You give
Copilot a Confluence feature page. It then works through the architecture with
you, step by step, and produces:

- the content of the page's **architecture cell** (Confluence storage-format HTML),
- the **draw.io diagram** and a locally rendered PNG preview,
- a list of **documentation updates** for the linked domain-model, use-case and
  status pages.

Copilot analyses and drafts. You decide and publish. Each feature lives in
`feature-work/<DFEA-KEY>/` and is versioned in Git.

## The workflow at a glance

```text
You: "Use feature-architecture-workflow for <feature URL>"
 │
 ├─ 1. Intake ....... Copilot captures the page, diagrams and linked pages and reads the code (read-only)
 ├─ 2. Assessment ... components, decisions D1.. with options, business questions B1..
 │                    ── Copilot STOPS here ──
 ├─ 3. Discussion ... you answer the B questions and choose the D options
 ├─ 4. Approval ..... you approve explicitly and ask for the version
 ├─ 5. Version vN ... HTML + draw.io + PNG + documentation updates, validated and visually checked → Ready
 ├─ 6. Publish ...... you update Confluence (Copilot never does)
 └─ 7. Changes ...... changed AKs or review feedback → impact review → next version
```

## Setup (once per machine)

Prerequisites:

- **GitHub Copilot CLI** with access to Claude models. Mechanical source capture
  runs in a helper agent on `claude-haiku-5.5`.
- **Python 3** (standard library only).
- **Atlassian MCP server** for Confluence/Jira. Run
  `prezius-architecture/automation/mcp-server/atlassian/install.sh`, then put your
  own `CONFLUENCE_PAT` and `JIRA_PAT` into the `atlassian` entry of
  `~/.copilot/mcp-config.json`.
- **Prezius application repositories** cloned under `~/development/projects/`
  (for example `prezius-application-scs`). Copilot only reads them and never
  pulls, so update them yourself before you start a feature.
- **Google Chrome or Chromium** to render the diagram locally (headless). Feature
  data is never sent to an online renderer.

Install:

```bash
git clone <repository-url> prezius-feature-work-mb
cd prezius-feature-work-mb
./copy-to-copilot.py --dry-run   # show what would be copied
./copy-to-copilot.py             # install skills and agents into ~/.copilot
```

Then run `/skills reload` in Copilot or start a new session.

The script copies `skills/` and `agents/` into `$COPILOT_HOME` (default
`~/.copilot`; pass a path to use another destination). It overwrites installed
files with the same names, including your own skills or agents if they have the
same names. It leaves all other installed files alone and never copies
`feature-work/` or credentials. It also writes a `workspace-root` pointer so the
skill can find this repository. **Re-run it after pulling skill changes or moving
the repository.**

## Using it

### Start a new feature

```text
Use feature-architecture-workflow for https://confluence.bit.admin.ch/spaces/EMK/pages/<id>/...
Additional context: <anything not on the page, e.g. agreements from a meeting>
```

You can write in English or German; artifacts are always in English. The
description style follows the DFEA-4758 feature page. Only its style is used,
not its scope.

### What you do at each stage

| Stage | Copilot | You |
|---|---|---|
| Initial assessment | Creates `feature-work/<KEY>/`, captures sources, writes `initial/assessment.md` and `decisions.md`, commits locally, then **stops** | Read the assessment. Answer the business questions (`B1`, ...) and choose an option for each decision (`D1`, ...) |
| Discussion | Updates the assessment and `decisions.md` | Iterate until the direction is right |
| Approval | Records your approval with a quote | Approve explicitly, e.g. *"I approve D1–D3 and B1 as discussed. Create v1."* |
| Version `vN` | Writes the HTML, diagram, PNG, `documentation-updates.md` and `changes.md`, validates them, views the render, marks the version **Ready** and commits it locally | Review the PNG, the HTML and `changes.md` |
| Publish | Nothing; it never writes to Confluence | Follow [Publish a version](#publish-a-version) |

"Continue", "looks good" or "sounds reasonable" are **not** approval. Copilot
creates a version only after you approve explicitly.

### Useful follow-up prompts

| Situation | Say something like |
|---|---|
| Resume in a new session | *"Continue DFEA-xxxx with feature-architecture-workflow."* The state is read from the files, not from chat memory. |
| AKs on the page changed | *"The AKs of DFEA-xxxx changed. Do an impact review for the next version."* |
| You edited the cell on Confluence | *"I edited the architecture cell of DFEA-xxxx on Confluence. Use my edits as the baseline for the next version."* |
| Small output fix, same scope | *"Correct the current version of DFEA-xxxx in place, without a new version: ..."* Only the latest Ready version can be corrected this way. |
| Approve now, finish the diagram later | *"I approve the architecture of v2; defer the diagram validation."* The status becomes *Approved (diagram deferred)*. |

Changed AKs, business rules or decisions always lead to a new review and a new
version. Existing versions are never edited for them.

### Publish a version

Copilot never publishes. Take the files from the latest `vN/`:

1. Upload `<KEY>-architecture.drawio` as the attachment named in the HTML's
   diagram macro. Skip this if the diagram is unchanged, e.g. after an HTML-only
   correction.
2. In the Confluence source editor, replace **only the architecture cell** with
   `<KEY>-architecture.html`. Check that the macro `revision` matches the
   uploaded attachment revision.
3. Apply `documentation-updates.md` to the linked pages, or hand it to whoever
   maintains them.
4. If you changed anything on Confluence while publishing, say so at the next
   iteration. Copilot then uses the published cell as the baseline.

Local versions (`v1`, `v2`, ...) are not Confluence page or attachment revisions.

## Where to look in a feature folder

Each feature has one folder, `feature-work/<KEY>/`. When publishing, you only
use the `.html`, the `.drawio` and `documentation-updates.md` of the latest
version. Everything else documents and secures the work.

| File / folder | Purpose | What you do |
|---|---|---|
| `README.md` | Scope, current stage, open points | Start here |
| `decisions.md` | Current decisions (`D1`, ...) and business answers (`B1`, ...) | Review; change them through Copilot |
| `versions.md` | Newest-first history, including the exact changed and unchanged FA points | Read before reviewing a new version |
| `initial/`, `reviews/vN/` | Initial assessment, or impact review before version N | Discuss and approve with Copilot |
| `vN/<KEY>-architecture.html` | Content of the architecture cell, not the whole page | Paste it into the cell when publishing |
| `vN/<KEY>-architecture.drawio` | Editable diagram source | Upload it as the diagram attachment |
| `vN/<KEY>-architecture.png` | Local preview of the rendered diagram | Review only; don't upload |
| `vN/documentation-updates.md` | Exact page, section and change for the linked domain-model, use-case, status and input pages | Apply in Confluence |
| `vN/changes.md` | Generated point-by-point before/after for this version | Read before publishing; don't edit |
| `vN/assessment.md`, `vN/decisions.md` | Snapshots of what was approved | Reference only |
| `ai/` folders | Sources, evidence, workflow state and hashes for Copilot | Nothing; never edit `ai/state.json` |

FA points are numbered rows (`#1`) and lettered subsections (`#1E`). A changed
row doesn't mean that all its subsections changed: `#1A` can change while `#1B`
stays the same. Unchanged text is carried over word for word.

Features created with the earlier layout (DFEA-4758, DFEA-4916, DFEA-4944) have
no root `README.md` or `ai/` folders; they keep `state.json` and `sources/` in
their original places. They still work and are not migrated automatically. On
request, Copilot can export compact reading views into `<KEY>/reading/` without
touching the original files (*"Create a reading view for DFEA-xxxx"*).

## Rules to know

- **Copilot never pushes, publishes or changes other repositories.** It reads
  Confluence and the application repositories and commits only the feature
  folder, locally. Pushing is up to you.
- **Shared repository:** run `git pull` before you start and push once a version
  is Ready. Only one person should work on a feature at a time, because the
  workflow state and fingerprints do not merge well.
- **Don't edit workflow files by hand.** Approved inputs (assessment, sources,
  decisions) and Ready versions are fingerprinted, and the helper refuses to
  continue after manual changes. Ask Copilot for a change, a new version or an
  explicit in-place correction.
- **Ready** means validated and visually checked locally. It does not mean
  published or accepted.
- Never put credentials or authentication headers into captured sources or
  commits.

### If the helper refuses

| Message (excerpt) | Meaning | What to do |
|---|---|---|
| `Inputs or decisions changed after approval` | Assessment, sources or decisions changed after your approval | Review the change with Copilot and approve again |
| `has changed; inspect its Git diff` | A Ready or approved version was edited outside the workflow | Ask Copilot to show the diff. Your edits are kept; you decide whether to adopt them as an explicit correction or start a new version |
| `Finish the draft or explicitly use review --supersede-draft` | Requirements changed while a version is still a Draft | Agree with Copilot to supersede the draft and start a new review |
| `Workspace not found; pass --repo` | The installed skill can't find this repository | Re-run `./copy-to-copilot.py` |

## Maintaining the skills

Edit skills and agents **in this repository**, never in `~/.copilot`, which is
only the deployment target. Then run `./copy-to-copilot.py`, test and commit.

| Path | Purpose |
|---|---|
| `skills/feature-architecture-workflow/` | The workflow itself (`SKILL.md`), templates, output contract (`references/output-layout.md`) and helper script |
| `skills/create-feature-architecture/` | AK, Confluence and code analysis |
| `skills/dazit-feature-architecture-html/` | Architecture-cell HTML, description style and validator |
| `skills/dazit-architecture-drawio/` | draw.io conventions, visual reference and validators |
| `skills/prezius-*` | Domain reference used by the `feature-architect` agent |
| `skills/create-usecase-description/` | Installed alongside, but not used by the workflow |
| `agents/feature-architect.agent.md` | Read-only domain expert for bounded questions |
| `agents/feature-source-collector.agent.md` | Fetches sources and runs validators (no interpretation) |
| `agents/kafka-expert.md` | Messaging and event-contract questions |
| `AGENTS.md` | Repository rules for Copilot sessions started in this repository |

```bash
python3 scripts/run_tests.py                                              # all tests
python3 skills/feature-architecture-workflow/scripts/feature_work.py --help  # helper CLI (normally run by Copilot)
git diff original-skills -- skills agents                                 # changes since the original skills
```

The tag `original-skills` marks the original skills and agents byte for byte.
Never move or amend it.
