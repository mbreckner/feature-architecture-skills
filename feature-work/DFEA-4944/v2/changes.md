# DFEA-4944 - Changes in v2

v1.1: rev 55 edits taken over (ABORTED, use-case/status links, AbortAnalysisSeriesUseCase, endpoint), #1E concrete protocol use cases, legacy fallback only for non-integrated methods (B4), Prüfberichtseditor (D5), PDF handover via existing event (D6), PAMS roles concretised (fachadmin abort + new lab admin role); HTML only, diagram pending

## Affected AKs, decisions and architecture sections

Baseline: v1 draft (superseded, not published as Ready) and its Confluence
copy edited by the user (page rev 55). AKs A1-G8 unchanged since rev 46.
v2 is the user's "v1.1".

| # | Section | Change | AKs | Decisions |
|---|---|---|---|---|
| 1 | A-D | User edits from rev 55 taken over: `ANALYSIS_ABORTED` renamed `ABORTED`; links to the status diagram (1967691435), use case pages "Abort AnalysisSeries" (2043388034) and "Finish analysis series" (786984843); use case name `AbortAnalysisSeriesUseCase`; endpoint `GET /api/ui/analysis-series` | G0-G5 | D1 (rename) |
| 1 | E | "Use cases need to be defined" replaced by: modify `SubmitAnalysisSeriesUseCase`, new save-protocol use cases, new validate-protocol use case (= effect of `ExtractAnalysisResultsUseCase`); handover via `PreziusLegacyFileAvailableEvent` made explicit; legacy CSV path only for non-integrated methods, A3 = manual modal (H) | A1-A3, E1-E4, F1, F4, F5 | D6 (new), B4 (superseded) |
| 1 | F | "Fixed templates, no template editor" corrected: Prüfberichtseditor with one editable layout per lab and placeholders; write with lab admin role | C1, C2 | D5 (refined) |
| 1 | G | CRUD scope stated (list/create/delete); read via existing analysis read role, write via new lab admin role | B1-B3, C3-C8, F2, F3 | - |
| 2 | D | CSV export / "csv importieren" only for non-integrated methods; Prüfberichtseditor page added | A2, A3, C1 | B4 |
| 3 | A | Concrete roles `prezius_%BAZG_@analysis_#delete` (experte, fachadmin) and `prezius_%NE_@analysis_#delete` (NE_emk_admin) | G2 | B2 (fachadmin added) |
| 3 | B | Read reuses `analysis_#read` (all EMK profiles); write = new role only for fachadmin (name to be defined) because `analysis_#update` is held by every EMK profile; now also covers C1 | B1, C1, C3, C6, F2, F3 | - |
| 4 | - | Legacy CSV path per integrated method only while its flag is off | A3 | B4 |
| Status table | - | User's "Needed?" column kept, filled for the #1E rows; first and third rows reflect B4 | G0, A1, A2 | B4 |

## Removed

- "Acceptance criteria mapping" table (removed by the user on the page; AK
  references stay in the section headings).
- "Diagram pending" note (removed by the user on the page).

## Preserved manual additions

Warning/cross emoticons used by the user as review markers (#1 E-G, #2 A-D,
#3 A-B, status table, B1) are kept unchanged; remove them on the page once
reviewed.

## Open / deferred

- B1 still deferred (owner: business).
- PAMS write role name and feature flag names to be defined.
- Diagram (draw.io + PNG) still not created; version stays **Draft**.

## Compatibility / release

- No Kafka contract change: `PreziusLegacyFileAvailableEvent` is reused
  unchanged (D6); input-scs, order-scs and document-service unchanged.
- `ABORTED` is internal to analysis-scs; no migration.
- PAMS: two new `analysis_#delete` roles and one new lab admin role must be
  ordered before release of #1 B / #1 F-G.
