# {{feature_key}} - Architecture Decisions

| ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status |
|---|---|---|---|---|---|

Use stable `D1`, `D2`, ... IDs only for real choices with credible alternatives.
Keep related AKs, the choice, one concise trade-off and its current status.
Exclude direct AK requirements, obvious baselines, implied caller adaptations,
typos and housekeeping. Do not copy lengthy evidence into the table.

Add a `## Business clarifications` table (`B1`, `B2`, ...) **only** when genuine
unresolved or business-decided ambiguities exist:

| ID / AKs | Question / business answer | Impact / agreed treatment | Status / owner |
|---|---|---|---|

Preserve answered and reopened IDs. Keep deferrals visibly open. Link supporting
facts in the active review's `ai/analysis.md`; approval quotations, dates and
fingerprints belong in root `ai/state.json` (legacy: `state.json`). Remove these
instructions and empty sections. Never add chat transcripts.

