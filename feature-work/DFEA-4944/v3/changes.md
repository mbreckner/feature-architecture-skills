# DFEA-4944 - Changes in v3

B4 reopened as open business question (proposal: CSV export/import only for the other methods), concrete PAMS role names (#3), one feature flag for the whole feature (D7, #4); first diagram

## Affected AKs, decisions and architecture sections

Baseline: v2 draft (superseded). Sources unchanged (page rev 55, AKs A1-G8
unchanged).

| # | Section | Change | AKs | Decisions |
|---|---|---|---|---|
| 1 | E | CSV export removal for Kupellation Au / ED-XRF marked as proposal (open B4); flag wording aligned to one feature flag | A2, A3 | B4 (reopened), D7 |
| 1 | F, G | Write role named `prezius_@analysis-masterdata_#update` | B1, C1, C3, C6, F2, F3 | - |
| 2 | D | CSV buttons only for non-integrated methods marked as proposal (B4) | A2 | B4 |
| 3 | A | Abort role check stated (all partners, like existing analysis roles) | G2 | - |
| 3 | B | Write role defined: tenant-less `prezius_@analysis-masterdata_#update` for `dbgr_emk_fachadmin`, covering lab master data and the Prüfberichtseditor | B1, C1, C3, C6, F2, F3 | - |
| 4 | - | One feature flag for the whole feature instead of an abort flag plus one flag per method; PAMS roles before switch-on | - | D7 (new) |
| Open questions | - | B4 added as open business question | A2, A3 | B4 |
| Diagram | - | First diagram: analysis-service (#1) and analysis-ui (#2) changed, both with the DFEA-4944 feature flag (#4); existing `PreziusLegacyFileAvailableEvent` handover to input-service (grey, unchanged); PAMS profiles (#3) outside the canvas | - | D6, D7 |

## Draw.io macro

First publication: attachment `dfea-4944-architecture`, `revision` 1
(intended first upload; adjust to the actual attachment revision after
upload), `diagramWidth` 1281, `height` 472 from the rendered model bounds.

## Open / deferred

- B1 (deferred) and B4 (asked to the business) are open.
- Feature flag name to be defined.

## Compatibility / release

- One feature flag; while off, all methods use the legacy CSV path.
- New PAMS roles: `prezius_%BAZG_@analysis_#delete`, `prezius_%NE_@analysis_#delete`,
  `prezius_@analysis-masterdata_#update`; order them before switching on.
- No Kafka contract change.
