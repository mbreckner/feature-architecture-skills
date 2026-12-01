# DFEA-4944 - Changes in v1

Initial architecture: new terminal AnalysisSeries status ANALYSIS_ABORTED with manual/automatic abort (G), lab protocol flow mapped onto existing statuses (D1), A-F high level in analysis-scs (D4/D5); HTML table only, diagram pending

## Affected AKs, decisions and architecture sections

Baseline: initial assessment (approved 2026-12-01), page revision 46.

| # | Component | AKs | Decisions / clarifications |
|---|---|---|---|
| 1 | prezius-analysis-service (A-H) | A1-A3, B1-B3, C1-C8, D1-D7, E1-E4, F1-F5, G0-G5 | D1, D2, D3, D4, D5, B1 (deferred), B4, B5 |
| 2 | prezius-analysis-ui (A-D) | A-F, G1-G8 | D1, D2 |
| 3 | PAMS | G2, B1, C3, C6, F2, F3 | B2 |
| 4 | Release | - | - |

## Deviations from the initial assessment

- **prezius-input-service has no row** (assessment component 3): generated test
  reports and protocol PDFs are handed over through the existing
  `PreziusLegacyFileAvailableEvent` (analysis-scs S3 object key -> input-scs,
  existing consumer), so input-scs needs no change. No scope change;
  output-level refinement only.
- Rows renumbered accordingly: PAMS = #3, Release = #4. These IDs are stable
  from v1 on.

## Open / deferred

- B1 explicitly deferred by the user (2026-12-01): v1 describes the proposed
  guard (no abort from `RESULT_AVAILABLE` once a position analysis is `DONE`)
  and lists B1 as open question. Owner: business (Epic Owner / Fach Labor).
- Diagram (draw.io + PNG) not created in v1 at the user's request; the version
  stays **Draft** until a diagram is rendered and reviewed.

## Compatibility / release

- No Kafka contract change, no new event, no change in order-scs, input-scs or
  document-service.
- New enum value `ANALYSIS_ABORTED` is internal to analysis-scs (UI and search
  only); no migration of existing series.
- Abort and integrated lab protocols are behind separate feature flags (#4).
