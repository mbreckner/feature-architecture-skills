# DFEA-4944 - Architecture versions

<!-- feature-work:versions:start -->
| Version | Created | Input snapshot | Changes | Approval | Status |
|---|---|---|---|---|---|
| [v1](v1/) | 2026-12-01T16:25:29+01:00 | [9a9b80b4063e](v1/sources/manifest.json) | Initial architecture: new terminal AnalysisSeries status ANALYSIS_ABORTED with manual/automatic abort (G), lab protocol flow mapped onto existing statuses (D1), A-F high level in analysis-scs (D4/D5); HTML table only, diagram pending | User 2026-12-01 16:25: "Please create v1 even though B1 is still open. But no diagram, only the html table". Decisions D1=A, D2=A, D3=A, D4=A, D5=B agreed; B2/B4/B5 resolved, B3 withdrawn (page rev 46), B1 explicitly deferred. | Superseded Draft |
| [v2](v2/) | 2026-12-02T13:36:33+01:00 | [aa1cac255840](v2/sources/manifest.json) | v1.1: rev 55 edits taken over (ABORTED, use-case/status links, AbortAnalysisSeriesUseCase, endpoint), #1E concrete protocol use cases, legacy fallback only for non-integrated methods (B4), Prüfberichtseditor (D5), PDF handover via existing event (D6), PAMS roles concretised (fachadmin abort + new lab admin role); HTML only, diagram pending | User 2026-12-02 (form): approve next version ("v1.1", produced as v2) with rev 55 edits, ABORTED rename, B4 superseded (legacy fallback only for non-integrated methods), D5 refined (in-app Prüfberichtseditor), D6=A (reuse PreziusLegacyFileAvailableEvent), B2 extended (fachadmin may abort); B1 still deferred. | Superseded Draft |
| [v3](v3/) | 2026-12-02T15:42:20+01:00 | [dcd9a3b6f703](v3/sources/manifest.json) | B4 reopened as open business question (proposal: CSV export/import only for the other methods), concrete PAMS role names (#3), one feature flag for the whole feature (D7, #4); first diagram | User 2026-12-02 15:4x: "Yes and also create the diagram" - approves v3: B4 reopened (asked business, proposal others-only), PAMS role names (analysis_#delete, prezius_@analysis-masterdata_#update, read reuses analysis_#read), D7=A one feature flag for the whole feature; B1 still deferred. | Ready |
<!-- feature-work:versions:end -->

## Notes

Local versions are independent of Confluence attachment revisions.
