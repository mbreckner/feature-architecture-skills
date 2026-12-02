# DFEA-4916 - Initial assessment

Baseline: DFEA-4916 page revision **35** and DFEA-4758 page revision **393**,
captured on 2026-11-27. DFEA-4758 (Part 1) is **planned, not implemented**; its
rows 1-16 are treated as the prerequisite baseline and are labelled as such.
Code baseline: see `initial/sources/manifest.json` (billing-scs checkout is on
`feature/ALVA-283-invoice-correction-flow-part2` @ `28d96c6`, not master).
The DFEA-4916 page currently embeds an outdated copy of the DFEA-4758
architecture cell; it will be replaced by this feature's own cell.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| 1 - prezius-application-service | React to invoice payment/expiry for agreement applications and trigger draft/cancel/refund via its existing lifecycle events. | AK6.1, AK6.4, AK6.5, AK6.7 |
| 2 - prezius-application-ui | Show the application invoice deeplink (EMK from draft, business partner from sent). AK4.x (Prezius Info) is covered by DFEA-4758 (B1). | AK6.6 |
| 3 - prezius-billing-service | Draft invoices with editable positions, release, delete, refund; separate invoice for manual agreement audits; NE upload as payment; search/authorization. | AK6.0-AK6.4, AK6.7-AK6.9, AK6.11-AK6.14, AK5.9 |
| 4 - prezius-billing-ui | Edit and release drafts via the 3-dot menu, new statuses, filter by draft and source, reference ID, deeplink parameters. | AK6.2, AK6.3, AK6.11, AK6.12 |
| 5 - prezius-audit-service | Manual "Audit Vereinbarungen" for agreement holders in all offices, invoice trigger, payment info, closing without report. | AK5.2, AK5.3, AK5.7, AK5.9, AK6.8, AK6.9 |
| 6 - prezius-audit-ui | Create agreement audits, invoice info banner and deeplink, close without report. | AK5.2, AK5.3, AK5.7, AK5.8 |
| 7 - prezius-input-service / -ui | Agreement audit documents and form link; invoice documents for audit invoices. | AK5.6, AK6.14 |
| 8 - Kafka events | Carry the new invoice source/statuses and the manual-audit lifecycle to billing. | AK6.3, AK6.8, AK5.9 |
| 9 - PAMS | Billing and audit role scopes per EMK group. | AK6.13, AK5.2 |
| 10 - Release | Feature flag for the agreement billing/audit functionality. | - |

## Draft architecture table

Superseded by the row-by-row reviewed and approved rows in
`initial/draft-rows.md` (rows #1-#9, all approved 2026-11-27; PAMS row dropped).

## Architecture decisions

### D1 - Billable kind for manual-audit invoices (AK6.8, AK6.9, AK5.8, AK6.11)

Application audits get **no own invoice**: they are billed on the application's
invoice (`APPLICATION`, `billableId = applicationId`). Only manual audits own an invoice.

| Option | Pros | Cons |
|---|---|---|
| A) New `BillableKind.AUDIT`, `billableId = auditCaseId` | One kind per billable owner; consumers filter cleanly (application-scs ignores, audit-scs consumes AUDIT); source filter AK6.11 is direct; deeplink `billableKind=AUDIT&billableId=<auditCaseId>` | Avro enum change in invoice events (consumer upgrade, forward compatibility); new `BillingType` |
| B) Reuse `BillableKind.MANUAL` + `billableId = auditCaseId` | No enum change | MANUAL today uses a random billableId and no owner; paid events cannot be distinguished; source filter needs an extra discriminator |
| C) Only `APPLICATION`, link audit via application | No change | Impossible for manual audits (no application) |

An audit therefore references *either* its application's invoice (via
`applicationId`) *or* its own AUDIT invoice - never two invoices.

**Recommendation:** A.  **Decision/status:** Agreed 2026-11-27 (see `decisions.md`).

### D2 - Editable draft positions (AK6.0, AK6.2)

`ApplicationBilling` has a single fixed fee and no positions; `ManualBilling` has `ManualBillingPosition`s.

| Option | Pros | Cons |
|---|---|---|
| A) Extend `ApplicationBilling` with positions; new `AuditBilling` with the same position type | Clear ownership per billing type | Two places using the position model; migration of existing application billings (empty list) |
| B) Add a second `ManualBilling` item to the application invoice for extra costs | Reuses existing model | Mixed items per invoice; ownership/cancel logic per item gets complex |
| C) Generic position-based billing reused for APPLICATION drafts and AUDIT | One model for all drafts | Larger refactoring of `ApplicationBilling` and SAP mapping |

**Recommendation:** A (reuse the `ManualBillingPosition` structure: fee rubric, cost, VAT).  **Decision/status:** Superseded 2026-11-30 - AK6.2 clarified: only the initially created costs are editable; no position model.

### D3 - Trigger for manual-audit invoices (AK6.8, AK5.9)

audit-scs publishes no created/deleted event today; cancel publishes `PreziusAuditCaseCanceledEvent`.

| Option | Pros | Cons |
|---|---|---|
| A) New `PreziusAuditCaseCreatedEvent` / `...DeletedEvent` (ids only) + existing canceled event; billing fetches details via audit API | Asynchronous, consistent with application flow and small-event principle | Two new events; billing needs a new audit API client |
| B) Synchronous REST call audit-scs -> billing | Immediate feedback | Tight coupling; failure handling in audit create/delete |

**Recommendation:** A.  **Decision/status:** Agreed 2026-11-27 (see `decisions.md`).

### D4 - Refund on cancellation of a paid invoice (AK6.3, AK6.7)

`Invoice.cancel()` on PAID already issues a ZKP5 correction but ends in `CANCELED`.

| Option | Pros | Cons |
|---|---|---|
| A) New status `REFUNDED` (PAID -> REFUNDED via ZKP5) | Matches AK6.3; explicit in events and UI | Enum/event change, status-transition update |
| B) Keep `CANCELED`, derive "refunded" from `paidAt` + correction | No model change | Implicit; filters and events cannot express it |

**Recommendation:** A.  **Decision/status:** Agreed 2026-11-27: **B** - no `REFUNDED`; `CANCELED` is sufficient.

### D5 - Invoice state in application and audit (AK5.3, AK6.6, AK6.9)

| Option | Pros | Cons |
|---|---|---|
| A) Consume existing invoice events (`Created` on release, `Paid`); derive DRAFT from own lifecycle (accepted application / created manual audit); small projection in audit-scs | No new events; matches existing application-scs pattern | Projection in audit-scs; draft deletion must be implied by own lifecycle |
| B) New draft lifecycle events from billing (`DraftCreated/Released/Deleted`) | Exact state everywhere | More events and consumers |
| C) UIs query billing API on demand | No projection | Cross-SCS UI coupling; authorization for business partners |

**Recommendation:** A.  **Decision/status:** Agreed 2026-11-27 (see `decisions.md`).

### D6 - UI for editing DRAFT costs (AK6.2, B5)

Only the single initially created cost is editable (B17). ALVA-286 (unmerged,
2026-11-24) introduces "Rechnungspositionen korrigieren" for manual invoices:
positions table with editable amounts, VAT and total, plus adding positions.

| Option | Pros | Cons |
|---|---|---|
| A) Reuse the ALVA-286 dialog in an edit-draft mode (single position, add/remove hidden); extend its positions query to DRAFT APPLICATION/AUDIT invoices; new edit/release endpoints | One cost-editing UI, shared VAT/total logic | Depends on ALVA-286 being merged; mode switch in a shared dialog |
| B) New small dialog (read-only fee rubric, amount, VAT, total) | Independent of ALVA-286 | Duplicated UI/VAT logic |

**Recommendation:** A.  **Decision/status:** Agreed 2026-12-02 (see `decisions.md`).

## Business questions

| ID | AK/page | Question or inconsistency | Impact | Status |
|---|---|---|---|---|
| B1 | AK4.1, AK4.1.A, AK4.7 | Inline comments: move Prezius-Info / "Meine Vereinbarungen" to DFEA-4758? | Scope of rows 2 and register-ui | Resolved 2026-12-02: AKs stay on the page but are already covered by DFEA-4758; no DFEA-4916 rows |
| B2 | AK4.10 | Meaning unclear (inline comment). | Scope | Resolved 2026-11-30: other tenants' agreements still count for order eligibility; covered by DFEA-4758 #11 |
| B3 | AK5.6 | Application-audit document logic reverts DFEA-4727; agreement audit form URL missing. | Rows 5, 7 | Resolved 2026-12-02: AK kept - first submission of agreement application audits without upload, check applies after a further document request; manual audits unchanged; documents stay in audit context. Form URLs still to be provided by EMK |
| B4 | AK5.8 | Invoice deeplink for all audits or only agreement audits? | Row 6 | Resolved: only agreement audits |
| B5 | AK6.2 | Where are draft positions edited and released (billing-ui invoice detail?); no Figma. | Row 4 | Resolved 2026-12-02: 3-dot menu "Rechnung bearbeiten" / "Rechnung freigeben"; no detail view; no manual draft deletion (see D6) |
| B6 | AK6.0 | V1 fee CHF 2000 (AK, DFEA-4758) vs CHF 2500 (Verrechnungsprinzipien). | Row 3 | Resolved: CHF 2000; 2500 was an assessment error |
| B7 | AK6.0 | "SAP elements?": fee rubrics / material numbers for audit effort and optional costs. | Row 3, SAP mapping | Resolved: defined in DFEA-4758 |
| B8 | AK6.13 | `dbgr_emk_fachadmin`: BOTH read vs BAZG update? | Row 9 | Resolved: no change, handled in DFEA-4758 |
| B9 | AK6.11, AK6.14 | Invoice office: application invoices are hardcoded `BAZG`; NE agreements need the application's control office (tenant filter, no SAP for NE). Confirm. | Row 3 | Resolved: use event v1.4.0 `controlOffice`; TODO for DFEA-4758 row 7a |
| B10 | AK6.14 | NE upload counts as payment only for agreement invoices or for all NE invoices? | Row 3 | Resolved: all NE invoices |
| B11 | Release | Reuse `DFEA_4758_AGREEMENTS` or new flag? | Row 10 | Resolved: reuse `DFEA_4758_AGREEMENTS` |
| B12 | AK6.5 | "Paid -> READY_FOR_APPROVAL independent of audit" vs DFEA-4758 approval requiring audit and final contract. | Row 1 | Resolved: paid -> READY_FOR_APPROVAL regardless of audit; approval needs completed audit |
