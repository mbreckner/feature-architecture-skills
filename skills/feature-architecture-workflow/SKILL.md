---
name: feature-architecture-workflow
description: "Creates and iterates Prezius DFEA feature architecture in prezius-feature-work-mb. Separates compact human documents from AI evidence, waits for explicit approval, then creates versioned English Confluence HTML and draw.io/PNG artifacts with exact changed/unchanged FA-point history."
---

# Review-first feature architecture

Use this skill for a feature-page URL, additional feature descriptions, a
request to continue an architecture discussion, or changed AKs requiring a new
version. This is the coordinator: it owns analysis, decisions and artifacts,
and delegates only mechanical work (see **Delegation** below).

## Repository and language

- All feature work belongs in **`prezius-feature-work-mb/feature-work/<DFEA-KEY>/`**.
  Never create a feature folder directly under development or in another repo.
- When installed, `workspace-root` beside this SKILL.md points to the source
  repository. When running from the repository, use that repository root.
  The helper accepts `--repo <path>` for an explicit location. If neither
  resolves to this workspace, ask for the repo path; do not guess or create one.
- Write generated architecture, assessments, decision logs and history in
  **English**. Respond in the user's English or German. Raw source snapshots
  and quoted UI labels/identifiers retain their original language.
- For new-format features, resume from `ai/README.md`, `ai/state.json`,
  root `README.md`, `decisions.md`, `versions.md` and the active assessment.
  Then read its `ai/analysis.md`, manifest and relevant saved evidence. They,
  not conversation memory alone, define the current stage.
- Existing schema-1 features retain root `state.json` and their original paths.
  The helper supports both layouts. Never move existing evidence or rewrite
  Ready snapshots to adopt the new layout automatically.
- Read application and architecture repositories without modifying them.
  No pulls, checkouts, implementation changes, registry changes or Confluence
  publication. Do not edit the installed personal skills during feature work.

## Helpers and reused skills

Use `scripts/feature_work.py` from this skill for folder/state/history changes.
It uses only Python's standard library. Examples below use `<helper>` for its
absolute path; put `--repo <workspace>` before the command if needed.

```bash
python3 <helper> init DFEA-4758 --url '<actual feature URL>'
python3 <helper> approve DFEA-4758 --note '<actual user approval and decision IDs>'
python3 <helper> new-version DFEA-4758 --changes '<agreed scope summary>'
python3 <helper> compare DFEA-4758
python3 <helper> sync-changes DFEA-4758
python3 <helper> ready DFEA-4758 --renderer '<actual local renderer>' \
  --visual-review '<actual visual inspection notes>'
python3 <helper> review DFEA-4758
python3 <helper> correct DFEA-4758 --note '<explicit request to correct the current version in place>'
python3 <helper> reading-view DFEA-4758  # optional, legacy features only
python3 <helper> approve-version DFEA-4758 --defer-diagram --diagram-from v1 \
  --note '<explicit approval of the architecture with diagram validation deferred>'
```

`approve` records a human decision; it does **not** obtain approval. Never call
it because a recommendation seems sensible or the user merely says "continue".
`ready` records visual review; it does **not** render or inspect the diagram.
`compare` inventories actual HTML; it does **not** approve or interpret changes.
`compare` / `sync-changes` apply only to new-format features. Legacy resumes keep
their manual `changes.md` and original validation/history procedure; an optional
`reading-view` export does not alter it.

`approve-version` is an explicit exception for human-approved architecture
whose diagram validation the user has deferred. It validates the HTML,
completed change/documentation records and approved-input fingerprints, then
records **Approved (diagram deferred)**, not Ready or published. It never
generates, copies or modifies draw.io/PNG artifacts. `--diagram-from vN` records
the retained source and its hash without claiming it matches the description.
This must not be used to finish an in-place Ready correction or bypass a
changed-input approval gate. Approved snapshots are immutable, and `review`
can start the next version from them without calling them Superseded Draft.
For an explicitly requested output-only correction of the current Approved
version, use `correct` before editing, preserve all approved inputs/decisions,
then repeat `approve-version --defer-diagram` after validation. The helper
records both snapshot hashes and retains the same version/deferral. A Ready
correction still requires normal Ready validation; this is not a downgrade path.

Use `create-feature-architecture` for evidence and change analysis,
`dazit-feature-architecture-html` for the HTML and
`dazit-architecture-drawio` for the diagram and real rendered preview.
The `create-usecase-description` skill is excluded from this workflow: do not
write into `prezius-architecture`.

Use `feature-architect` or `kafka-expert` only for a bounded question requiring
their separate context. Supply current snapshots, baseline and unresolved
decisions. They are read-only support, not decision makers or parallel owners
of the feature folder.

## Human documents and AI records

Read [references/output-layout.md](references/output-layout.md) for the exact
layout, change-record contract and legacy export rules before generating work.

- New features use visible `ai/` areas at root and inside each review/version.
  Put verbatim captures and `manifest.json` in `<review>/ai/sources/`, detailed
  factual AK/code/decision evidence in `<review>/ai/analysis.md`, and operational
  state/approval quotations in root `ai/state.json`.
- Keep human files compact but architecturally useful: purpose, component scope,
  relevant behavior/interfaces, real options/trade-offs, agreed answers and
  material open risks. Keep exact page/section/field/transition details needed to
  execute `documentation-updates.md`. No arbitrary word limits or lost context.
- Do not put exhaustive mappings, source inventories, approval-form commentary,
  raw validator output, renderer metadata or hashes in human files. Link their
  factual AI records. Do not retain chat transcripts or private reasoning logs.
- Root `decisions.md` owns current agreed D/B decisions; AI evidence supports it,
  never silently overrides it. Versions snapshot both human and AI inputs.
- Root `README.md` is the human entry point. Fill its purpose and open/actions
  sections; preserve generated status markers. Root `versions.md` is the only
  short cross-version overview. Do not add a per-version short README/overview.
- Version `ai/changes.json` owns the verified delta. The helper renders root
  history and readable `vN/changes.md` details from it; do not maintain two
  independent summaries or hand-edit generated change views.
- New conventions apply to new outputs, not retroactive rewrites. Legacy features
  remain resumable in their old layout. Only on explicit request, `reading-view`
  exports compact views under `<KEY>/reading/`, outside original snapshots.
  Missing/ambiguous historical comparisons remain visibly pending.

## Incremental edits: preserve unchanged text

When answers or review feedback affect an existing FA, patch the approved
baseline rather than regenerate its descriptions.

- Map each agreed functional, API/event-contract, authorization or release
  change to the smallest affected `#` and lettered section before editing.
  Record the exact row/subsection allowlist in the review's `ai/analysis.md`
  before approval, then in version `ai/changes.json`. Root history must list
  both changed and unchanged FA IDs explicitly. An answered question alone is
  not a reason to rewrite text.
- If a `#` has no functional change, copy its entire row verbatim: wording,
  headings, identifiers, links, markup, ordering and review markers. Within a
  changed row, preserve unchanged lettered sections and still-accurate
  paragraphs verbatim. A changed parent row does not authorize rewriting all
  its children.
- Apply style guidance only to new or necessarily changed content. Do not
  paraphrase, shorten, translate, tidy grammar, rename headings, replace links
  or reformat unchanged sections for consistency.
- If unchanged text genuinely needs a nonfunctional correction, explain the
  reason and exact affected `#` first and obtain explicit user approval.
  Correct only that approved exception, not the surrounding wording.
- Compare preserved HTML blocks against the authoritative baseline before
  `ready`. Remove only your incidental rewrites; never erase the architect's
  edits or unexpected worktree changes. Resolve a conflicting baseline with
  the user instead.
- Report which sections changed and which stayed verbatim, separately from
  functional-scope equivalence. Identify any approved wording-only exception.
  The normal approval and version/correction gates still apply.

## Delegation

To save tokens, delegate mechanical work to the `feature-source-collector`
agent and pass `model: claude-haiku-5.5` explicitly in the task call:

- fetching and saving the feature page, the linked pages the coordinator
  selected, and their attachments/diagrams verbatim into `<review>/ai/sources/`;
- updating `<review>/ai/sources/manifest.json` entries;
- recording repository baselines (commit, branch, dirty state);
- running the HTML/draw.io/marker validators and the local PNG render, with
  technical reports in `vN/ai/` and the preview PNG in `vN/`.

For legacy features, supply the existing `sources/` and report paths instead.
Never ask the collector to relocate sources or change their interpretation.

Give it the absolute target directory, the exact URLs/page IDs or commands,
and the expected report. Independent fetches may run as parallel collectors.

The coordinator (main model) keeps everything requiring judgment: choosing
relevant links, reading the saved sources itself, AK extraction, code reading,
assessment, decisions and business questions, writing HTML/draw.io/markdown
artifacts, fixing validator findings, viewing the rendered PNG, `approve`,
`ready`, `correct` and commits. Never rely on a collector summary for AK
content; read the saved files. Verify the manifest before approval.

## 1. Intake and extraction

1. Fetch the supplied page, identify the DFEA key from its title/content and
   verify that the page and user context refer to that feature. Resolve a
   conflicting key before creating folders. DFEA-4758 is the style reference,
   not the default feature to create.
2. Run `init` for a new feature. If it already exists, read and resume it;
   do not initialize again or overwrite existing work.
3. Capture the feature page and **all its diagrams**: embedded/visible image
   exports and native draw.io attachments where available. Discover the
   Confluence tools before use; use the page-with-attachments download tool
   with the review's `ai/sources/` directory. Preserve source filenames or record
   their original-to-local mapping. Do not silently drop unsupported diagrams.
   Delegate the download to `feature-source-collector`.
4. Fetch necessary linked use-case, domain, state, configuration, UI and
   dependency pages and their relevant diagrams. Follow only relevant links,
   not the whole Confluence space. Reuse unchanged snapshots; refresh them
   when the user supplies changed AKs or a newer page revision. The
   coordinator selects the links; `feature-source-collector` fetches them.
5. Save supplementary user descriptions in `ai/sources/additional-context.md`,
   with date and whether they clarify or override an AK. Conflicts need a
   recorded decision, not silent precedence.
6. Maintain `ai/sources/manifest.json` (entries and repository baselines may be
   written by `feature-source-collector`; the coordinator verifies them) with:
   - `feature_url`, `captured_at`, and `status`: `pending`, `complete` or `partial`;
   - pages: URL, page ID, revision when available, local filename;
   - attachments/diagrams: name, MIME type, local file, actual revision/status;
   - relevant repository paths, inspected commits, dirty state and baseline;
   - additional context and missing resources with reasons and their impact.
   Use `null` plus an explicit explanation if a revision was not returned.
   Never infer a revision from a local version number.
7. Do not store credentials, cookies or authentication headers. Use local
   rendering and never send feature data to a third-party diagram renderer.
   If extraction is partial, report the missing evidence and whether it blocks
   architecture decisions. A `partial` manifest is not proof of completeness.

## 2. Initial assessment and stop

Fill `initial/assessment.md` and root `README.md` using the bundled templates.
Put detailed supporting evidence in `initial/ai/analysis.md`, not the short
assessment. Remove their pending markers/instructions only once complete:

- **Component overview:** one short business-readable statement per component,
  with relevant AK IDs. No API paths, DTOs, Java classes or implementation flows.
- **Architecture decisions:** keep this compact and high-signal — **only real
  architecture decisions (`D1`, `D2`, ...) where two or more viable ways** of
  solving the problem exist (e.g. reusing vs adding a lifecycle flow, merged
  polymorphic API vs separate endpoints, event payload enrichment vs REST
  lookup, local read projection vs synchronous REST call, migration mechanism,
  cross-UI deeplink resolution). Always state the **Decision**, **Alternatives
  considered**, and **Rationale / trade-off**. **Never** record direct AK/feature
  requirements that leave only one path (adding an enum value, adding a required
  domain field, setting fees, uniqueness rules, standard PAMS role matrices),
  obvious baselines ("extend existing services, no new SCS"), mandatory caller
  adaptations already implied by another decision (fold briefly into that
  decision), or scoping/housekeeping notes.
- **Business questions:** separate IDs `B1`, `B2`, ... **only** for genuine
  unresolved or business-decided domain ambiguities/contradictions in the AKs.
  Simple typos or drafting mistakes in an existing architecture table that get
  fixed in place are **not** business clarifications — omit them from
  `decisions.md`, and omit the `Business clarifications` section entirely when
  none remain.

Record only those real decisions in root `decisions.md` using the lean table
(`ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status`).
Do not bloat `decisions.md` with turn-by-turn review transcripts, "Evidence and
interpretation" essays, or approval-form commentary (approval records belong in
`ai/state.json`, supporting confirmation provenance in `ai/analysis.md`). Present the short
overview and open topics in the user's language, using the question tool where
an actual choice is needed, then **stop**. No final HTML, feature architecture
diagram or `v1/` may be created at this stage. Source diagrams are inputs, not
new final architecture diagrams.

Persist the intake locally in Git, scoped only to this feature folder, unless
the user asks to keep it uncommitted. Never push or include unrelated changes.

## 3. Discussion and approval gate

- Keep the chosen option, concise rationale, related AKs, current status and any
  superseded decision in `decisions.md`. Keep detailed confirmation provenance
  and evidence in `ai/analysis.md`. Preserve decision IDs.
- Blocking business questions and architecture choices must be resolved or
  explicitly deferred by the user. A deferral needs impact, owner/dependency
  and agreed treatment in the architecture. Nonblocking open questions remain
  visible; never describe them as resolved.
- Update the assessment to reflect the agreed direction. Once the user
  explicitly approves it and requests the version, call `approve` with a
  faithful note/quote and decision IDs.
- The helper fingerprints the assessment, AI analysis, sources and decisions.
  Changes to these after approval invalidate it; discuss/approve the changed
  scope again. Do not bypass this check by editing `ai/state.json`.

## 4. Numbered architecture version

Run `new-version` with a concise scope/change summary. It creates the next `vN/`,
snapshots human/AI inputs and adds a **Draft** entry to root `versions.md`. It never
reuses an existing version folder. The explicit output-correction exception
below does not use `new-version`.

Produce, in that folder only:

- `<KEY>-architecture.html`: valid Confluence storage-format content for the
  **existing architecture cell**, including the diagram macro and
  `# | Component | FF? | Description` table, not a full page.
- `<KEY>-architecture.drawio`: the editable native XML source.
- `<KEY>-architecture.png`: the latest actual locally rendered and viewed PNG.
- `documentation-updates.md`: linked domain/use-case/input/config/status pages,
  the exact sections/rows/nodes to update manually and associated architecture IDs.
  Do not edit those pages or architecture repository files.
- `ai/changes.json`: complete verified delta by AK, business question, decision,
  component, documentation and release, plus the full FA comparison below.
- `changes.md`: generated readable details from that record, including concise
  point-by-point before/after notes and exact unchanged IDs. No duplicate short
  version overview, raw approval quotations or technical inventories.
- `ai/validation.md` and renderer/check reports: technical output records.
  Approved `assessment.md`, `decisions.md`, `ai/analysis.md` and `ai/sources/`
  have already been snapshotted. Do not append output logs to approved analysis.

Use **DFEA-4758's description style**, as captured in the HTML skill's
`references/description-style.md`: lettered sections by domain, actual use
case, endpoint or integration with concrete scope and linked documentation.
Not a Java implementation walkthrough and not vague "adapt service" wording.
Its open points and feature scope are not requirements for this feature.

Link each changed use-case name in the relevant change bullet to its specific
Confluence use-case/flow page so developers can open the affected diagram
directly. A generic parent link in the section header alone is insufficient.
Use supplied diagram anchors when available, never invented URLs; preserve
unrelated unchanged sections.
For an existing FA, this style applies only to new or necessarily changed
parts; preserve all unaffected sections as specified above.

Separate backend `-service` and `-ui` rows; shared types, events, PAMS and release
may have their own rows. `FF?` is Yes/No/TBD at the actual interpreting component,
with partial section coverage explained. Keep table and yellow-marker IDs
identical and stable across versions. Never reuse a removed ID for a different
logical change. Make removals/deferrals explicit in the change log.

Keep Confluence manual additions and real attachment macro metadata. Local v2
does not imply attachment revision 2. Describe the actual uploaded revision or
the intended first publication, and tell the user to attach the source and
replace only the architecture cell.

### Exact changed and unchanged FA points

After producing the HTML, run `compare`. Default baseline: previous local
version, including a Superseded Draft; v1 without a captured FA uses the approved
initial assessment and classifies its points Initial. If the user explicitly
selects a published FA baseline, capture its architecture-cell HTML in approved
sources before approval and pass `--baseline vN/ai/sources/<file>.html
--baseline-label '<actual revision/context>'`. Do not invent a baseline.

Complete `ai/changes.json` according to the reference:

- Inventory **every** numbered row (`#1`) and lettered subsection (`#1E`) in
  baseline/current HTML, including unchanged, added and removed points.
  `compare` captures these automatically; never remove points to shorten a view.
- Check the proposed statuses against the actual content. A row is unchanged
  only if its metadata and every subsection are unchanged. A changed parent
  does not hide unchanged children. Unchanged AKs do not imply unchanged FA.
- For changed points, classify substantive vs explicitly authorized wording-only
  changes and give concise before/after detail plus related AK/D/B IDs.
  Keep new/removed points and deferred scope explicit.
- Pure formatting/layout changes are artifact changes, not fictitious
  functional changes. Record the specific authorization for any necessary
  formatting-only change to otherwise unchanged FA blocks. Still verify exact
  preservation; normalized content comparison is not proof of verbatim markup.
- Record changed AKs, answered/reopened/deferred business questions, affected
  decisions and scope, and material documentation/compatibility/release effects.
  Mark verified unchanged/not-applicable categories explicitly; never turn
  unknown/pending evidence into "unchanged".
- Set the record to complete only after review, then run `sync-changes`.
  This renders the detail table and central overview, including exact changed
  and unchanged FA IDs. Rerun `compare` after HTML edits and review stale details.

## 5. Validation, history and persistence

Run the existing HTML, draw.io and marker checks; fix errors and warnings.
Render the latest XML with a real local draw.io/mxGraph renderer and **view**
the result against the bundled visual reference. Validator and render runs may
be delegated to `feature-source-collector`; fixing findings and the visual
review stay with the coordinator. Check routing, labels,
backend/UI separation, colors, glyphs and release markers. Regenerate the PNG
after every source/layout edit and synchronize HTML macro dimensions.

Complete `documentation-updates.md` and the change record; run `sync-changes`.
Only after actual visual
review, call `ready` with the renderer and truthful inspection notes. The
helper verifies full FA comparison coverage and the actual HTML baseline,
reruns validators, records hashes/review in `ai/validation.md`, sets the
history entry to **Ready**, and fingerprints the complete human/AI version.
Also verify the changed-section allowlist and exact preservation of all
unchanged HTML blocks; structural validation alone cannot detect wording drift.

If rendering or evidence remains blocked, retain **Draft** and state the
limitation plainly. Never call `ready` with an approximation, copied preview
or fabricated review. Ready means locally validated, not published or approved
by Confluence.

Commit ready feature artifacts locally, scoped only to this feature folder,
unless the user requests otherwise. Preserve unrelated staged/worktree changes,
never amend old Git commits, and include the standard Copilot co-author trailer.
Do not add a remote or push. `versions.md` is generated between its markers;
preserve manual notes outside them.

## 6. Later iterations

1. From Ready, run `review`. It creates `reviews/v<N+1>/` with copies of the last
   `ai/sources/` marked pending and fresh human assessment / AI analysis
   templates. Initial and previous version snapshots stay unchanged.
2. Capture changed pages, diagrams and user context there; update the manifest.
   Compare every changed/removed AK and reopened decision with the prior version.
3. Present the short impact summary, new alternatives and business questions.
   Reuse agreed choices that still hold; do not reopen unrelated decisions.
   Identify the required `#`/lettered deltas and carry all other descriptions
   forward verbatim instead of recreating the component table.
4. Follow the same explicit approval gate and create the next version.
   Compare the actual FA points and complete `ai/changes.json`; generate the
   detailed `changes.md` and root `versions.md` from that record.

**Review feedback on the published cell.** The architect may edit the
architecture cell on Confluence and then ask for an update. Fetch the current
page revision and diff it against the snapshot to check whether only the
cell changed or AKs changed too. Use the edited cell as the baseline for the
next version and learn the style rules from those edits (see the HTML
skill). Answer every review question with evidence from the AK text and the
code. If an answer would change a decision or clarification, ask the user
first. The helper has only integer versions: a requested "v1.1" becomes the
next version (with `--supersede-draft` from a Draft), labelled as such in
the change record and generated `changes.md`.

If a ready snapshot has been manually changed, the helper refuses a new review.
Inspect the Git diff with the user and preserve those changes; do not restore
or overwrite them automatically. Establish the intended baseline explicitly.

If requirements or decisions change during a Draft, stop generation. With
explicit user agreement, `review <KEY> --supersede-draft` preserves that folder,
marks it **Superseded Draft**, and opens a new impact review for the next
number. Do not edit state or overwrite the draft to bypass renewed approval.

## Explicit output-only corrections to the current version

Ready versions stay immutable by default. If the user **explicitly requests
correcting the current version in place without a new version**, and the
approved assessment, sources and decisions are unchanged, use
`correct <KEY> --note '<actual authorization>'` before editing its outputs
(pass `--update-decisions` as well only when the user explicitly requests
curating/updating `decisions.md` in the current version while keeping sources
and `assessment.md` / `ai/analysis.md` unchanged, and keep root `decisions.md` synchronized with
`v<N>/decisions.md`).
Do not treat "continue", a routine update request or a recommendation as this
authorization.

If the latest Ready outputs were edited outside the workflow, preserve them
and obtain explicit user authorization before adopting that baseline. Use
`correct <KEY> --adopt-current-snapshot <exact-current-directory-sha256> --note
'<actual authorization>'` only for that authorized adoption. The helper keeps
the recorded and adopted snapshot hashes, rejects changed approved inputs and
changes to older Ready versions, and reopens the latest version as Draft.
An inexact/stale hash is rejected. This does not mark the edited output valid:
normal artifact checks and visual review still precede `ready`. Ask separately
before necessary wording-only or syntax-only repairs; never hand-edit the
recorded fingerprints or restore the architect's edits to bypass the gate.

The helper verifies the Ready snapshot and approved-input fingerprints,
retains the previous snapshot hash and authorization in correction history,
and reopens only the latest version as Draft. An untouched, freshly generated
next-version review may be discarded; a review with any manual edits is
preserved and blocks the operation.

For the new format, complete the correction entry created in the existing
version's `ai/changes.json`, rerun `compare` after HTML edits, and generate its
`changes.md` and root history with `sync-changes`. For legacy versions, retain the
existing manual `changes.md` procedure. Never change approved input snapshots
to record output corrections. Correct only the authorized sections.
If the correction is explicitly HTML-only and the XML is byte-unchanged, keep
the XML and PNG unchanged: verify the existing real-render source hash and
Ready-preview hashes, and view that PNG again. Do not regenerate unaffected
artifacts. If XML or layout changes, rerender and visually inspect the current
XML. Synchronize the HTML and run `ready` again.
This records a new validated snapshot under the same version number.
Commit normally; do not amend the earlier Git commit or fabricate attachment
revisions. Changed AKs, business rules or architecture decisions still require
the normal review/approval/new-version workflow.
