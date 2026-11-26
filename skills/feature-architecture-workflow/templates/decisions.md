# {{feature_key}} - Architecture Decisions

| ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status |
|---|---|---|---|---|---|

Record **only real architecture decisions** (`D1`, `D2`, ...) where **two or more
viable approaches** exist and a choice with trade-offs is made. If there is no
credible alternative, omit the row.

Exclude:
- Direct AK/feature requirements with only one obvious implementation (e.g.
  adding an enum value, adding a required domain field, setting fee amounts,
  uniqueness rules, standard PAMS role matrices).
- Obvious baselines ("extend existing service rather than creating a new SCS").
- Mandatory caller adaptations implied by another decision (mention briefly in
  that decision instead of adding a separate row).
- Draft/table mistakes fixed in place or workflow/scoping housekeeping (e.g.
  ignoring an unrelated Confluence page).

Add a `## Business clarifications` table (`B1`, `B2`, ...) **only** when genuine
unresolved or business-decided domain ambiguities remain. Omit empty sections,
chat transcripts, and approval-process commentary (approvals live in `state.json`
and `versions.md`).

