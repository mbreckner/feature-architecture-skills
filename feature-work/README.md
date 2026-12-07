# Feature work - files and what to do with them

One folder per feature: `feature-work/<DFEA-KEY>/`. In short, you only act on
the architecture `.html`, the `.drawio` and `documentation-updates.md` of the
latest version. Everything else documents and secures the work.

## Feature folder (`<DFEA-KEY>/`)

| File / folder | Purpose | What you do |
|---|---|---|
| `TODO.md` | Open TODOs and non-blocking open questions | Tell Copilot when items are done |
| `decisions.md` | Current architecture decisions (`D1`, ...) and business answers (`B1`, ...) | Review when decisions change |
| `versions.md` | History of all versions with approval and status (generated) | Nothing |
| `state.json` | Workflow state: stage, approval, fingerprints | Never edit by hand |
| `initial/` | Initial assessment, approved draft rows and the original sources | Reference only |
| `reviews/v<N>/` | Impact review for the next version after changed AKs | Discuss and approve with Copilot |

## Version folder (`v<N>/`)

| File | Purpose | What you do |
|---|---|---|
| `<KEY>-architecture.html` | Content of the architecture cell (Confluence storage format), not the whole page | Replace the cell content in the Confluence source editor |
| `<KEY>-architecture.drawio` | Editable diagram source | Upload as the diagram attachment named in the HTML macro |
| `<KEY>-architecture.png` | Local preview of the rendered diagram | Review only; not uploaded |
| `documentation-updates.md` | Manual edits for the linked domain model, use case, status and input pages: architecture ID, page, section and required change | Apply them in Confluence, or hand them to whoever maintains those pages |
| `changes.md` | What changed compared to the previous version, including in-place corrections, affected AKs/decisions, compatibility and release notes, and publication hints | Read before publishing; use as release notes for reviewers |
| `assessment.md` | Snapshot of the approved assessment: components, options per decision, business questions | Reference only |
| `decisions.md` | Snapshot of the decisions at version time (the live log is the root `decisions.md`) | Reference only |
| `validation.md` | Validator results, file hashes and the recorded visual review | Nothing; it records that this version was checked |
| `rendering.json` | Technical renderer report (bounds, shapes, hashes) | Nothing |
| `sources/` | Frozen inputs: Confluence snapshots, diagrams, user context, code baselines | Nothing; later reviews compare against them |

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
