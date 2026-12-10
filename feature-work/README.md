# Feature work - files and what to do with them

One folder per feature: `feature-work/<DFEA-KEY>/`. In short, you only act on
the architecture `.html`, the `.drawio` and `documentation-updates.md` of the
latest version. Everything else documents and secures the work.

## Feature folder (`<DFEA-KEY>/`)

| File / folder | Purpose | What you do |
|---|---|---|
| `TODO.md` | Open TODOs and non-blocking open questions | Tell Copilot when items are done |
| `README.md` | Purpose, current stage, links and material open actions | Start here |
| `decisions.md` | Concise current architecture decisions (`D1`, ...) and business answers (`B1`, ...) | Review when decisions change |
| `versions.md` | Short newest-first history: AKs, answers, decisions, exact changed/unchanged FA rows and subsections | Read before reviewing a new version |
| `ai/README.md` | AI resume order and evidence map | Normally no action |
| `ai/state.json` | Workflow state: stage, approval quotations, fingerprints | Never edit by hand |
| `initial/` | Short assessment plus detailed `ai/analysis.md` and verbatim `ai/sources/` | Review the assessment; follow evidence links when needed |
| `reviews/v<N>/` | Impact review for the next version after changed AKs | Discuss and approve with Copilot |

## Version folder (`v<N>/`)

| File | Purpose | What you do |
|---|---|---|
| `<KEY>-architecture.html` | Content of the architecture cell (Confluence storage format), not the whole page | Replace the cell content in the Confluence source editor |
| `<KEY>-architecture.drawio` | Editable diagram source | Upload as the diagram attachment named in the HTML macro |
| `<KEY>-architecture.png` | Local preview of the rendered diagram | Review only; not uploaded |
| `documentation-updates.md` | Manual edits for the linked domain model, use case, status and input pages: architecture ID, page, section and required change | Apply them in Confluence, or hand them to whoever maintains those pages |
| `changes.md` | Generated point-by-point before/after details, unchanged IDs, AK/business/decision changes, compatibility and publication implications | Read before publishing; edit the underlying record through Copilot, not this generated view |
| `assessment.md` | Snapshot of the approved assessment: components, options per decision, business questions | Reference only |
| `decisions.md` | Snapshot of the decisions at version time (the live log is the root `decisions.md`) | Reference only |
| `ai/analysis.md` | Frozen factual AK/code/decision mappings and detailed evidence | Follow links when checking a claim |
| `ai/changes.json` | Single change record with full baseline/current FA inventories and exact per-point statuses | Copilot completes and verifies it, then generates the human views |
| `ai/validation.md` | Validator results, file hashes and the recorded visual review | Nothing; it records that this version was checked |
| `ai/rendering.json`, `ai/diagram-checks.json` | Technical renderer/check reports, when produced | Nothing |
| `ai/sources/` | Frozen inputs: Confluence snapshots, diagrams, user context, code baselines | Nothing; later reviews compare against them |

These are the new-format paths. The short overview exists only in root
`versions.md`; there is no duplicate per-version overview. `changes.md` retains
the readable detail table. A changed row (`#1`) does not imply every subsection
changed: `#1A` may change while `#1B` explicitly remains unchanged. Added/removed
points and unknown/pending comparisons are distinct. Unchanged AKs alone never
prove unchanged FA content.

Existing legacy features keep root `state.json`, stage-local `sources/` and
version-local `validation.md`/renderer reports; they are not automatically
relocated. On explicit request, `reading-view <KEY>` creates `<KEY>/reading/`
with compact navigation/history/decision views and AI provenance. This leaves
all original files and Ready snapshots unchanged, and refuses to overwrite
manually edited reading files. Original Ready status does not certify a newly
derived comparison; missing historical evidence remains pending.

Snapshots and validated outputs are fingerprinted. Do not edit them by hand:
the helper then refuses the next review. Ask Copilot for a new version or an
explicit in-place correction instead.

## Publishing a version

1. Upload `<KEY>-architecture.drawio` as the attachment named in the macro
   (diagram unchanged after a correction: skip this step).
2. Replace only the architecture cell with `<KEY>-architecture.html`; check
   that the macro `revision` matches the actual attachment revision.
3. Apply `documentation-updates.md`.
4. Tell Copilot, so `TODO.md` is updated.
