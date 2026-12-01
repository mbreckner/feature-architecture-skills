# DFEA-4944 - Architecture Decisions

| ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status |
|---|---|---|---|---|---|
| D1 | Lab protocol flow in the `AnalysisSeries` status model (A1, A2, E1-E4, F1, F4, F5, G0) | Recommended: no new status; protocol work in `ANALYSIS_STARTED`, validation = `ANALYSIS_STARTED` -> `RESULT_AVAILABLE`; only new status is `ANALYSIS_ABORTED` | New `VALIDATION_PENDING` status; separate protocol lifecycle | Same model for integrated and legacy methods; no AK requires a visible handover/rework loop | Open |
| D2 | Scope of automatic abort (G4) | Recommended: evaluated only when finishing the series | Also on every deferral incl. cross-series deferral | Matches "am Ende der Analyse"; no status change without lab action | Open |
| D3 | Inform other services about abort (G3) | Recommended: no new event | New `PreziusAnalysisSeriesAborted` consumed by order-scs/input-scs | Consistent with existing deferral at finishing; no contract change | Open |
| D4 | Placement of lab functionality (NAK.B1) | Recommended: integrate into prezius-analysis-scs | New lab SCS | Protocol is part of the series lifecycle; avoids cross-service status sync | Open |
| D5 | Test report generation (C1, C2, D6, E4, F5) | Recommended: prezius-document-service with fixed EMKA BAZG/NE templates | Generation inside analysis-service | Existing generation pattern, central templates; preview needs a sync interface | Open |
