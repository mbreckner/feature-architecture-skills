# DFEA-4944 - Initial assessment

Baseline: DFEA-4944 page revision **46** (2026-12-01; rev 45 of 2026-11-27 kept,
rev 46 only removes the "Behalten für MVP?" table - all AKs unchanged), linked PROV page
936336029 revision **52**, captured 2026-12-01. Code baseline: all inspected
repositories on `master` = `origin/master`, clean (see
`initial/sources/manifest.json`; analysis-scs @ `3a6ead9`).

Treatment (user, 2026-12-01, `sources/additional-context.md`): AK section **G**
and the mapping of the new lab flow onto the `AnalysisSeries` status model are
described in full detail; sections **A-F** only high level ("shadow
architecture" - screens, scale interface, user/template management are
specified by the developers together with the lab during implementation).

## Current state (code, analysis-scs)

- `AnalysisSeries` (UI: "Protokoll") is linear:
  `DRAFT` ("Entwurf") -> `ANALYSIS_STARTED` ("Analyse in Bearbeitung", submit:
  CSV export to S3 + `PreziusAnalysisSeriesSubmittedEvent`) -> `RESULT_AVAILABLE`
  ("Resultat vorhanden", result/report import from the legacy tool via S3) ->
  `DONE` ("Analyse abgeschlossen", finish series, or automatically when every
  position analysis is `DONE`). No abort, no delete of a series.
- `PositionAnalysis` already has `DEFERRED` (UI: "Zurückgestellt"), terminal,
  reachable from `IN_REVIEW` and `RESULT_AVAILABLE`. Finishing a series today
  lets the user finish or defer all open positions - and the series always
  ends in `DONE`, even if every position was deferred. Finishing a position also
  defers analyses of the same order position in other series.
- Deferred positions can be put into a new series (existing behaviour).
- Series status is internal to analysis-scs (no event, no consumer elsewhere).
  order-scs only stores series/protocol/test-report references from
  `PreziusAnalysisSeriesSubmittedEvent`; input-scs creates the
  `ANALYSIS_SERIES` document context from the same event.
- Precedent for G: order-scs "Stornierung" = `OrderStatus.ABORTED`, protected by
  PAMS `order:delete` (PROV page: "storniert ... analog Stornierung im order-scs").
- Positions are created in the order of the request list, and the CSV/protocol
  sorts by creation time, so G6/G7 need no backend change.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| 1 - prezius-analysis-service | **G:** new terminal series status "Analyse abgebrochen", manual abort by admins, automatic abort when a series ends with all positions deferred, status filter. **A/E/F (high level):** integrated lab protocols for "Kupellation Au" and "ED-XRF" fed with the series data, calculation, validation by an authorised validator, results/reports flow back into the existing series lifecycle. **B/C/D/F (high level):** test report generation (D5), lab user management incl. signature, report template configuration (EMKA BAZG/NE, STS logo), methods/remarks catalogues, manual test reports, reference alloys/devices. | G0-G5, A1-A3, B1-B3, C1-C8, D1-D7, E1-E4, F1-F5 |
| 2 - prezius-analysis-ui | **G:** "Öffnen"/"Löschen" in the protocol overview menu, new status label/filter, "select all" and selection-order preservation, sticky dialog buttons. **A-F (high level):** protocol screens, lab admin pages, manual report modal, scale input. | G1-G8, A-F |
| 3 - prezius-input-service | High level: store generated test reports and protocol PDFs in the existing analysis-series/position document contexts instead of the presigned-URL legacy upload; no new document type expected. | A2, E4, F5 |
| 4 - PAMS | New `analysis` operation for abort (`dbgr_emk_experte`, `NE_emk_admin`); write permission for the lab admin pages (`dbgr_emk_fachadmin`); validator authorisation from lab user management. | G2, B1, C3, C6, F2, F3 |
| 5 - Release | Feature flag per integrated test method (progressive replacement of the legacy tool); separate flag for the abort functionality (G0-G5). | - |

No change expected in prezius-order-scs, prezius-document-service (publication at position finishing unchanged) and Kafka contracts (see D3, D5).

## Target status model `AnalysisSeries` (AK G + lab flow)

**One new status:** `ANALYSIS_ABORTED` ("Analyse abgebrochen"), terminal.
**No new status** for the integrated lab protocol (see D1) and **no new
`PositionAnalysis` status** - "zurückgestellt" is the existing `DEFERRED`.

| From | To | Trigger | Guard / effect | New? |
|---|---|---|---|---|
| `DRAFT` | `ANALYSIS_STARTED` | Submit protocol | Integrated methods: protocol initialised with the series data (A1); CSV export stays available for all methods (B4) | Trigger extended |
| `DRAFT` | `ANALYSIS_ABORTED` | "Löschen" (admin) | All position analyses -> `DEFERRED` | **New** |
| `ANALYSIS_STARTED` | `RESULT_AVAILABLE` | a) Result import from legacy tool (existing, also fallback for integrated methods, B4) / b) **validation of the integrated protocol** by the designated validator | b) generates test reports, transfers results (A2, E4, F5); protocol read-only afterwards | Trigger b) new |
| `ANALYSIS_STARTED` | `ANALYSIS_ABORTED` | "Löschen" (admin) | All position analyses -> `DEFERRED` | **New** |
| `RESULT_AVAILABLE` | `DONE` | Finish series / last position finished (existing) | At least one position `DONE` | Guard refined |
| `RESULT_AVAILABLE` | `ANALYSIS_ABORTED` | a) "Löschen" (admin) / b) **automatic** when finishing the series leaves all positions `DEFERRED` (G4) | a) only if no position is `DONE` (B1); open positions -> `DEFERRED` | **New** |
| `DONE`, `ANALYSIS_ABORTED` | - | terminal | "Öffnen" only (read-only) | - |

## Architecture decisions

### D1 - Lab protocol flow in the `AnalysisSeries` status model (A1, A2, E1-E4, F1, F4, F5, G0)

| Option | Pros | Cons |
|---|---|---|
| A) **No new status**: protocol data entry, calculation and validator assignment happen in `ANALYSIS_STARTED`; validation = transition to `RESULT_AVAILABLE` (same target as the legacy result import) | Same model for integrated and legacy methods; no change to overview/filter semantics except G5; the AKs only require "designated validator, changeable before validation" - no handover or rework loop | "Waiting for validation" is not visible in the overview status (only inside the protocol) |
| B) New status e.g. `VALIDATION_PENDING` between `ANALYSIS_STARTED` and `RESULT_AVAILABLE` | Visible handover examiner -> validator, filterable | Extra transitions incl. back-transition for rework; not required by any AK; differs between integrated and legacy methods |
| C) Separate protocol lifecycle (own status) next to the series status | Decoupled lab model | Two status models for one business object; synchronisation rules needed |

**Recommendation:** A. A "ready for validation" indication can be added inside the protocol screen if the lab asks for it during development.
**Decision/status:** Agreed 2026-12-01 (A).

### D2 - Scope of the automatic abort (G4)

| Option | Pros | Cons |
|---|---|---|
| A) Evaluated only when the series is finished ("am Ende der Analyse"): if all positions end `DEFERRED` -> `ANALYSIS_ABORTED`, else `DONE` | Explicit user action; matches AK wording; small change in the existing finish use case | A series whose positions were all deferred by another series stays open until someone finishes or aborts it |
| B) Also evaluated whenever a position is deferred and no open position remains (incl. cross-series deferral when the same order position is finished in another series) | Series never stays "orphaned" | Series in "Analyse in Bearbeitung" may switch to aborted without lab action; more trigger points |

**Recommendation:** A.  **Decision/status:** Agreed 2026-12-01 (A).

### D3 - Inform other services about an aborted series (G3)

| Option | Pros | Cons |
|---|---|---|
| A) **No new event**: abort is internal to analysis-scs, like today's deferral at finishing | No contract change; order-scs references are overwritten when the position is submitted in a new series | Order detail keeps showing the protocol/test-report reference of the aborted series until resubmission |
| B) New event `PreziusAnalysisSeriesAborted` consumed by order-scs (clear references) and input-scs (lock protocol documents) | Order view always consistent | New Avro contract, two new consumers, rollout ordering |

**Recommendation:** A (consistent with the existing deferral behaviour).  **Decision/status:** Agreed 2026-12-01 (A).

### D4 - Placement of the lab functionality (NAK.B1)

| Option | Pros | Cons |
|---|---|---|
| A) Integrate into prezius-analysis-scs (service + UI) | Protocol is part of the series lifecycle (D1) - no cross-service status sync; AKs already name analysis-scs; one team/deployment | analysis-scs grows (lab admin pages, catalogues, devices) |
| B) New SCS (e.g. lab/protocol service) | Clear separation, own release cycle | Status coupling via events/API with analysis-scs; new infrastructure (DB, S3, PAMS, pipeline) for a small user group |

**Recommendation:** A.  **Decision/status:** Agreed 2026-12-01 (A).

### D5 - Where test reports are generated (C1, C2, D6, E4, F5)

| Option | Pros | Cons |
|---|---|---|
| A) prezius-document-service (Docbox/Chartera templates for EMKA BAZG / NE) | Existing Prezius document generation pattern; templates stay centrally managed (C1 MVP note: no template editor, templates remain at BBL) | document-service is event-driven today; preview (D6) needs a synchronous call |
| B) In prezius-analysis-service | Synchronous preview trivial; no cross-service call | New PDF/template capability in a domain service; templates outside the central template management |

**Recommendation (initial):** A.  **Decision/status:** Agreed 2026-12-01: **B** - test reports are not generated by an external Prezius service today (the legacy tool generates them; document-service only publishes them at position finishing), so generation stays in prezius-analysis-service.

## Business questions

| ID | AK/page | Question or inconsistency | Impact | Status |
|---|---|---|---|---|
| B1 | G1, G3 | G1 allows "Löschen" for every not-finished series, incl. "Resultat vorhanden". If positions there are already individually finished (`DONE`, already reported to order-scs), they cannot be deferred. Proposal: "Löschen" only while no position is `DONE`; otherwise use "Protokoll abschliessen" with "Zurückstellen". | Abort guard | Open - explicitly deferred by the user 2026-12-01: owner business (Epic Owner / Fach Labor); v1 describes the proposed guard and lists B1 as open question |
| B2 | G2 | Which PAMS profiles are the "Admin-Profile (MA BAZG und NE)" for G2 - the same as `dbgr_emk_fachadmin` used for the lab admin pages, or separate BAZG/NE admin groups? | PAMS row | Resolved 2026-12-01: `dbgr_emk_experte` (BAZG) and `NE_emk_admin` (NE); lab admin pages keep `dbgr_emk_fachadmin` as per AKs |
| B3 | Page column "Behalten für MVP?" | Is the MVP column binding for this package? | Scope | Withdrawn 2026-12-01: column removed from the page (rev 46); all AKs A1-G8 in scope as written |
| B4 | A3, MVP note A3 | For methods with integrated protocol: does the legacy CSV export/result import stay available as fallback (special cases)? Both paths end in `RESULT_AVAILABLE`, so no status impact, but the submit step must know whether to export the CSV. | Submit / import behaviour | Resolved 2026-12-01: yes, legacy path stays available |
| B5 | E4, F5 | May a validated protocol be reopened for corrections? Proposal: no (ISO 17025 traceability); correction via abort (if no position `DONE`) and a new series. | Back-transition `RESULT_AVAILABLE` -> `ANALYSIS_STARTED` | Resolved 2026-12-01: no reopening |
