# DFEA-4944 - Manual documentation updates for v1

| Architecture ID/section | Confluence page | Part to update | Required change |
|---|---|---|---|
| #1 A, status table | [Status Transition Diagrams](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/982865385/Status+Transition+Diagrams) (rev 71) | New section "AnalysisSeriesStatus" (page currently only covers ApplicationStatus) | Add the series status model `DRAFT` -> `ANALYSIS_STARTED` -> `RESULT_AVAILABLE` -> `DONE` plus new terminal `ANALYSIS_ABORTED` reachable from `DRAFT`, `ANALYSIS_STARTED`, `RESULT_AVAILABLE`; triggers and guards as in the HTML status table; validation of the integrated protocol as second trigger to `RESULT_AVAILABLE` |
| #1 A | [Domain Models](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/887580024) - analysis domain model subpage | `AnalysisSeries.status` enum | Add value `ANALYSIS_ABORTED`; note that `PositionAnalysisStatus` is unchanged (`DEFERRED` = "zurückgestellt") |
| #1 B | [Use Cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/892451972) - analysis subpages | New use case "Abort analysis series" | Inputs: analysis series ID; guards: not `DONE`/`ANALYSIS_ABORTED`, abort permission, from `RESULT_AVAILABLE` only without `DONE` position analyses (B1 pending); effect: open position analyses -> `DEFERRED`, series -> `ANALYSIS_ABORTED`; no event |
| #1 C | Use Cases - "Finish analysis series" | Result of the use case | All position analyses `DEFERRED` after finishing -> `ANALYSIS_ABORTED` instead of `DONE` |
| #1 D | Use Cases - "Search analysis series" | Status filter input | Add `ANALYSIS_ABORTED` |
| #1 E-H | Use Cases - analysis subpages | New use cases (lab protocols, report generation, lab master data, manual reports) | To be documented by the dev team together with the lab during implementation (shadow architecture); not part of this version |
| #3 | PAMS role documentation ([Rollenmodell](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/666094163)) | analysis permissions | New abort operation for `dbgr_emk_experte` and `NE_emk_admin`; lab master data write for `dbgr_emk_fachadmin` |

The analysis-specific subpages of Domain Models and Use Cases were not captured
in this workflow; locate them under the linked parent pages.
