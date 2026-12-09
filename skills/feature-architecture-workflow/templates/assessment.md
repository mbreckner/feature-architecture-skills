# {{feature_key}} - {{assessment_title}}

<!-- assessment-pending -->

**Scope / baseline:** State the feature boundary and the comparison baseline in
one short paragraph. Link detailed evidence in `ai/analysis.md`.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|

Use one short business-readable statement per component, not an implementation
walkthrough.

## Architecture decisions

| ID / AKs | Choice or recommendation | Viable alternative | Main trade-off | Status |
|---|---|---|---|---|

Only real choices with credible alternatives belong here. Keep direct AK
requirements, obvious baselines and table typos out. Reference stable D/B IDs
from the feature-root `decisions.md`; each version includes its frozen copy.
Avoid phase-dependent `../` links in this assessment, which is copied unchanged
into its version. A recommendation is not an approval.

## Business questions

| ID | AK/page | Question or inconsistency | Impact | Status |
|---|---|---|---|---|

If none remain, state that explicitly. Separate unresolved business rules from
architecture alternatives. Keep the impact, owner and agreed treatment of
deferred questions visible. Remove unused headings, these instructions and the
pending marker once complete. Put exhaustive AK mappings, code references and
source comparisons in `ai/analysis.md`, not here.
