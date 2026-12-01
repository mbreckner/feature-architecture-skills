# DFEA-4944 - Draft architecture rows (for review, no diagram)

Draft based on the agreed decisions (D1-D4 = A, D5 = B, 2026-12-01), the
resolved B4/B5 and the open proposal B1 (B2/B3 open with the business). Rows 1-2 are detailed for AK G and the status model;
everything else is intentionally high level ("shadow architecture", details
defined by devs with the lab). Not yet approved.

## #1 prezius-analysis-service - FF: Yes (A-D: abort flag; E-H: flag per integrated test method)

**A) Extend `AnalysisSeriesStatus` - new status `ANALYSIS_ABORTED`** ("Analyse abgebrochen") (AK.G0) - Status Transition Diagrams
- New terminal status; no new `PositionAnalysisStatus` - "zurückgestellt" is the existing `DEFERRED`
- New transitions: `DRAFT` / `ANALYSIS_STARTED` / `RESULT_AVAILABLE` -> `ANALYSIS_ABORTED`
- Existing transitions unchanged: `DRAFT` -> `ANALYSIS_STARTED` -> `RESULT_AVAILABLE` -> `DONE`
- No new status for the integrated lab protocol (see C)

**B) New use case "Abort analysis series"** (AK.G1-G3)
- Allowed for series not in `DONE` / `ANALYSIS_ABORTED`; PAMS operation see #5
- Sets all open position analyses (`IN_REVIEW`, `RESULT_AVAILABLE`) to `DEFERRED` and the series to `ANALYSIS_ABORTED`; deferred positions can be put into a new series as today
- From `RESULT_AVAILABLE` only if no position analysis is `DONE` (B1)
- Already imported results and protocol/test-report documents remain as history; no event is published (D3), order-scs references are replaced on resubmission

**C) Modify "Finish analysis series"** (AK.G4)
- If, after finishing/deferring the open positions, every position analysis is `DEFERRED`, the series moves to `ANALYSIS_ABORTED` instead of `DONE`; otherwise `DONE` as today
- Evaluated only at finishing (D2); the automatic `DONE` when the last position is finished is unchanged

**D) Extend search** (AK.G5)
- Status filter accepts `ANALYSIS_ABORTED`

**E) Integrated lab protocols within the existing lifecycle** (AK.A1, A2, E1, E4, F1, F5) - high level
- Submit (`DRAFT` -> `ANALYSIS_STARTED`): for test methods with integrated protocol (`GOLD_CUPELLATION`, `ED_XRF_ANALYSIS`) the protocol is initialised with the series data that today goes into the CSV; the CSV export and the legacy result import stay available for all methods as fallback (B4) - both paths lead to `RESULT_AVAILABLE`
- `ANALYSIS_STARTED`: protocol data entry, calculation, result confirmation ("OK", averages), selection of methods/remarks and validator
- Validation by the designated validator = transition `ANALYSIS_STARTED` -> `RESULT_AVAILABLE`: results are written to the position analyses and test reports/protocol PDF are generated (see F) and stored (#3) - same outcome as the legacy result import; the protocol is read-only afterwards, no reopening (B5) - corrections via abort and a new series
- Calculation rules, protocol structure (tests, samples, repetitions, XRF CSV import, Q-check) are specified with the lab during development

**F) Test report generation** (AK.C1, C2, D6, E4, F5) - high level (D5)
- Generated inside the service from fixed, business-approved templates for EMKA BAZG and EMKA NE (up to 20 results, validator signature, STS logo switchable, customer language); no template editor
- Publication to the business partner unchanged (document-service at position finishing)

**G) Lab master data** (AK.B1-B3, C3-C8, F2, F3) - high level
- Lab users (name, e-mail, lab location, Windows user ID, validator flag, signature image in S3); validator check against the logged-in user
- Methods and standard remarks (DE/FR/IT/EN); XRF reference alloys and devices
- Scope of the admin pages according to B3

**H) Manual test reports** (AK.D1-D7) - high level, scope according to B3
- Report data from the position/order, chosen examiner, methods, remarks and 1-12 results; preview with signature and validation by the designated validator

## #2 prezius-analysis-ui - FF: Yes (same flags as #1)

**A) Protocol overview** (AK.G1, G2, G5)
- Three-dot menu with "Öffnen" and "Löschen"; "Löschen" only for series not in "Analyse abgeschlossen" / "Analyse abgebrochen" and only with the abort permission (#5); confirmation dialog
- New status label/filter "Analyse abgebrochen" (DE/FR/IT/EN)

**B) Finish protocol modal** (AK.G4)
- Hint that the protocol becomes "Analyse abgebrochen" if all positions are deferred

**C) New protocol - order/position selection** (AK.G6-G8)
- Checkbox "alle Positionen auswählen"; positions are sent in displayed order (backend keeps request order)
- Positions of multiple orders are listed in the chronological order the orders were selected
- Confirm/cancel buttons always visible at the bottom of the dialog

**D) Lab screens** (AK.A, B-F) - high level
- Protocol screens for "Kupellation Au" and "ED-XRF" incl. efficient scale input (Mettler micro-balances, interface defined with the lab; scope per B3) and XRF CSV import
- Lab admin pages (users, report configuration, catalogues, reference alloys, devices) and manual report modal according to B3

## #3 prezius-input-service - FF: No

**A) Store generated documents** (AK.A2, E4, F5) - high level
- Generated test reports and protocol PDF are stored in the existing `ANALYSIS_SERIES` / position document contexts (existing document types `TEST_REPORT`, `ANALYSIS_PROTOCOL`), replacing the presigned-URL upload for integrated methods; publication to the business partner remains at position finishing (unchanged)

## #4 PAMS - FF: No

- New operation on `analysis` (e.g. `analysis:delete`, analogous to `order:delete` for order "Stornierung") for abort; granted to the EMK admin profiles BAZG and NE (B2) (AK.G2)
- Write access to the lab admin pages for `dbgr_emk_fachadmin`; read for all EMK profiles BAZG/NE (AK.B1, C3, C6, F2, F3)

## #5 Release - FF: Yes

- Feature flag per integrated test method (progressive replacement of the legacy tool, legacy path remains for other methods)
- Separate feature flag for abort (G0-G5), so it can be released independently of the lab protocols
