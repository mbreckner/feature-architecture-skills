# DFEA-4944 - Manual documentation updates for v2

| Architecture ID/section | Confluence page | Part to update | Required change |
|---|---|---|---|
| #1 A, status table | [Status Diagram anaylsis](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1967691435/Status+Diagram+anaylsis) (created by the user) | AnalysisSeries status diagram | Terminal `ABORTED` reachable from `DRAFT`, `ANALYSIS_STARTED`, `RESULT_AVAILABLE`; validation of the integrated protocol as second trigger `ANALYSIS_STARTED` -> `RESULT_AVAILABLE`; guards as in the HTML status table |
| #1 A | [Domain Models](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/887580024) - analysis domain model subpage | `AnalysisSeries.status` enum | Add `ABORTED`; `PositionAnalysisStatus` unchanged (`DEFERRED` = "zurückgestellt") |
| #1 B | [Abort AnalysisSeries](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2043388034/Abort+AnalysisSeries) (created by the user) | Use case `AbortAnalysisSeriesUseCase` | Guards: not `DONE`/`ABORTED`, `analysis_#delete`, from `RESULT_AVAILABLE` only without `DONE` position analyses (B1 pending); effect: open position analyses -> `DEFERRED`, series -> `ABORTED`; no event |
| #1 C | [Finish analysis series](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/786984843/Finish+analysis+series) | Result | All position analyses `DEFERRED` after finishing -> `ABORTED` instead of `DONE` |
| #1 D | [Use Cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/892451972) - "Search analysis series" (`GET /api/ui/analysis-series`) | Status filter input | Add `ABORTED` |
| #1 E | Use Cases - "Submit analysis series" | Flow | Integrated methods (flag on): initialise protocol, no CSV export |
| #1 E | Use Cases - "Extract analysis results" | Scope note | Only for non-integrated methods; the new validate-protocol use case has the same effect incl. `PreziusLegacyFileAvailableEvent` |
| #1 E-H | Use Cases - analysis subpages | New use cases (save/validate protocol, Prüfberichtseditor, lab master data, manual reports) | Documented by the dev team with the lab during implementation (shadow architecture) |
| #3 A | PAMS profiles [dbgr_emk_experte](https://confluence.bit.admin.ch/spaces/DPORTPAMS/pages/282018622), [dbgr_emk_fachadmin](https://confluence.bit.admin.ch/spaces/DPORTPAMS/pages/1005379499), [NE_emk_admin](https://confluence.bit.admin.ch/spaces/DPORTPAMS/pages/503562989) | Anwendungsrollen table | Add `prezius_%BAZG_@analysis_#delete` (experte, fachadmin) / `prezius_%NE_@analysis_#delete` (NE_emk_admin) |
| #3 B | PAMS profile [dbgr_emk_fachadmin](https://confluence.bit.admin.ch/spaces/DPORTPAMS/pages/1005379499) | Anwendungsrollen table | Add the new lab admin role (name to be defined); verify `NE_emk_basis` (508353287) holds `prezius_%NE_@analysis_#read` |
