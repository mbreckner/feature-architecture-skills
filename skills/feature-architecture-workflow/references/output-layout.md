# Human documents and AI records

New features use layout/schema 2. Existing schema-1 features keep their original
paths and fingerprints; do not move or rewrite them automatically.

```text
<KEY>/
  README.md                         # purpose, current stage, open actions
  decisions.md                      # concise current D/B decisions
  versions.md                       # central short version overviews only
  ai/
    README.md                       # AI resume order
    state.json                      # phase, approval quotes, fingerprints
  initial/                          # later reviews: reviews/vN/
    assessment.md                   # compact human review
    ai/
      analysis.md                   # factual AK/code/decision evidence
      sources/manifest.json         # verbatim sources and provenance
  vN/
    <KEY>-architecture.html
    <KEY>-architecture.drawio
    <KEY>-architecture.png
    assessment.md                   # approved readable snapshot
    decisions.md                    # approved readable snapshot
    documentation-updates.md        # precise manual actions
    changes.md                      # generated readable details
    ai/
      analysis.md                   # approved evidence snapshot
      sources/
      changes.json                  # single factual change record
      validation.md                 # raw checks, hashes, visual attestation
      rendering.json                # when produced by the renderer
      diagram-checks.json           # when produced by diagram tooling
```

Human documents retain relevant behavior, constraints, interfaces, alternatives,
trade-offs, open risks and stable IDs. Use short paragraphs/focused tables, not
arbitrary length limits. Put exhaustive mappings, source/code references,
inventories, approval quotations, raw checks and hashes in `ai/`. These are
factual records, not transcripts or private reasoning. Keep exact documentation
actions and concrete HTML scope readable; do not shorten them into vague prose.
Preserve unchanged FA text verbatim, even if it is longer than new prose.

## Change record

`new-version` creates `vN/ai/changes.json` pending. After writing the architecture
HTML, run `compare`. It inventories the actual table and proposes mechanical
point statuses; it does not decide whether a change is substantive or approved.
Complete the factual record, then run `sync-changes`. Both `vN/changes.md` and
root `versions.md` are rendered from this record. Do not edit them independently.
Manual notes outside root history markers are preserved.

- `schema_version`: `1` for the change-record format (not the feature layout).
- `status`: `pending` or `complete`. Ready requires complete.
- `summary`: concise scope/change summary.
- `baseline`: `kind` (`initial`, `version`, `published`), feature-relative `path`
  or `null`, and human `label`. Version baselines must name the previous local
  version, even if it is a Superseded Draft. A published baseline must be captured
  in the current version's approved `ai/sources/`. Use `compare --baseline
  vN/ai/sources/cell.html --baseline-label 'actual revision and context'` only
  for an explicitly selected baseline. Without an FA baseline, v1 points are
  Initial, not fictitiously Added/Unchanged.
- `categories`: `aks`, `business`, `decisions`, `components`, `documentation`,
  `release`. Each has `status` (`pending`, `unchanged`, `changed`,
  `not-applicable`), a short verified `summary`, and `items`. Changed categories
  need items with `id`, `status`, `before`, `after`, `note`. Item statuses include
  added/changed/removed/answered/reopened/deferred/withdrawn/superseded/unchanged.
  Keep still-open questions distinct from newly answered questions.
- `fa.baseline` / `fa.current`: complete helper-captured inventories, including
  text, links, metadata and HTML. Never curate away unchanged points.
- `fa.points`: one entry per ID in the union of both inventories. Each contains
  `id`, `status`, `kind`, `before`, `after`, `note`, `related`.
- `artifact_changes`: concise diagram/layout/publication changes. Entries have
  `summary`, `points` and `authorization`. For approved formatting-only changes
  to otherwise unchanged FA blocks, name the affected IDs and actual
  authorization here. Do not use this to authorize incidental restyling.
- `corrections`: one entry per explicit in-place correction, with `summary`,
  `points` and `artifacts`. The actual authorization/hashes stay in AI state.

Example authored point (the full record/inventories are created by the helper):

```json
{
  "id": "#1E",
  "status": "changed",
  "kind": "substantive",
  "before": "One flag per method.",
  "after": "One feature-wide flag.",
  "note": "Methods go live together.",
  "related": ["D7", "AK.A2"]
}
```

## Exact FA comparison

An FA point is a numbered row (`#1`) or lettered subsection (`#1E`). New HTML
uses direct description-cell paragraphs/headings starting `A)`, `B)`, etc.
Keep IDs stable; never reuse a removed ID. Resolve ambiguous/duplicate headings
before claiming a complete comparison.

- Classify every row and subsection as Changed, Unchanged, Added, Removed or
  Initial. Pending is visible during drafting and cannot pass Ready.
- `compare` proposes statuses from actual baseline/current content. It retains
  authored detail only while the corresponding before/after inventory matches.
  Rerunning after changed HTML resets the record to pending.
- A changed point needs `kind` = `substantive` or `wording` and concise `before`
  and `after` descriptions. Initial/added points use `kind` = `initial`/`added`
  and need `after`; removed points use `kind` = `removed` and need `before`.
  Unchanged points retain `kind` = `none`. Cite related AK/D/B IDs where relevant.
- Parent rows roll up section changes as well as their own metadata. An
  unchanged row requires every child and its metadata to be unchanged. The
  helper can use `kind` = `roll-up` for rows changed only through their children.
- Unchanged AKs do not imply unchanged FA. Unchanged is a verified comparison,
  never "not mentioned in the change log". Root history explicitly lists exact
  IDs for changed, unchanged, added, removed and initial points; it never says
  "all others unchanged".
- Content comparison covers wording, section order, component/FF metadata,
  hyperlinks, literal examples and integration/macro references. Whitespace in
  code/preformatted examples is preserved because it can change a rule. Pure
  prose whitespace/markup changes are separate artifact changes. Verify
  preserved blocks verbatim as well:
  the helper's content comparison is not proof of byte-for-byte preservation.
- Report changed-scope equivalence separately from verbatim preservation. Any
  necessary wording-only exception still needs explicit user approval recorded
  in the approved analysis. Do not rewrite unaffected descriptions for style.

`changes.md` has a compact point-by-point table:
`FA point | Status | Before -> after / note | Related AKs / D / B`.
Root `versions.md` has short newest-first entries: baseline/status, changed AKs,
business answers, decisions/components, exact FA IDs, material documentation/
release effects and links. No per-version short README/overview is added.

## Legacy reading views

`reading-view <KEY>` is an explicit opt-in export for schema-1 features. It
creates only `<KEY>/reading/`: compact navigation, history, decision links and
AI comparison/provenance records. Original root files and numbered snapshots
remain byte-unchanged, including approvals and hashes. The export never changes
the supported legacy storage layout.

Legacy source summaries are quoted as recorded, not reinterpreted as answers.
Unavailable/ambiguous historical FA evidence is explicitly pending. An original
Ready status does not mean the new comparison is verified. Regeneration checks
the recorded baseline and refuses to overwrite manually edited/extra reading
files; preserve them explicitly before regenerating. No automatic migration,
publication or deployment is implied.
