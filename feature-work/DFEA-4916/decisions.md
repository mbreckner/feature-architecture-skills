# DFEA-4916 - Architecture Decisions

| ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status |
|---|---|---|---|---|---|
| D1 | Billable kind for manual-audit invoices | New `BillableKind.AUDIT` (`billableId = auditCaseId`) for manual audits only; application audits are billed on the application invoice (`APPLICATION`, `billableId = applicationId`), so an audit references exactly one invoice | Reuse `MANUAL`; only `APPLICATION` | Clean owner per invoice and direct source filter, at the cost of an Avro enum change in invoice events | Agreed 2026-11-27 |
| D2 | Editable draft positions | Positions on `ApplicationBilling` and new `AuditBilling`, reusing the `ManualBillingPosition` structure | Second ManualBilling item; generic draft billing | Clear ownership per billing type vs migration of existing application billings | Superseded 2026-11-30: AK6.2 clarified - only the initially created costs (`registrationCosts` / `auditCosts`) are editable, no position model |
| D3 | Manual-audit invoice trigger | New `PreziusAuditCaseCreatedEvent` (auditCaseId, origin, legalBasis, businessPartnerId, controlOffice) and `PreziusAuditCaseDeletedEvent` + existing `PreziusAuditCaseCanceledEvent`; no new public audit API (audit-scs has none today) | Synchronous REST audit-scs -> billing | Loose coupling vs two new events; identifiers/enums in the event avoid a new public API | Agreed 2026-11-27 |
| D4 | Paid invoice on cancellation | No `REFUNDED` status; cancelling a PAID invoice stays `CANCELED` (existing ZKP5 correction) | New status `REFUNDED` | Consumers only need to know that the invoice is cancelled; no enum/event change | Agreed 2026-11-27 |
| D6 | UI for editing DRAFT costs (AK6.2, B5) | "Rechnung bearbeiten" in the 3-dot menu reuses the ALVA-286 dialog "Rechnungspositionen korrigieren" in an edit-draft mode (single position, amount editable, add/remove hidden); billing extends the ALVA-286 positions query to DRAFT APPLICATION/AUDIT invoices and adds edit/release endpoints | New small edit dialog | One consistent cost-editing UI and VAT/total logic vs dependency on ALVA-286 being merged first and a mode switch in the shared dialog | Agreed 2026-12-02 |
| D5 | Invoice state in application/audit | Consume existing invoice events (`Created` on release, `Paid`) and derive DRAFT from own lifecycle | New draft events; UI API reads | No new billing events vs small projection in audit-scs | Agreed 2026-11-27 |

## Business clarifications

| ID | Topic | Answer | Status |
|---|---|---|---|
| B6 | V1 fee | CHF 2000 (AK and DFEA-4758); the earlier "2500" note was an assessment error | Resolved |
| B7 | SAP elements for agreement fees | Defined in DFEA-4758 | Resolved |
| B8 | `dbgr_emk_fachadmin` scope | No change; handled in DFEA-4758 | Resolved |
| B9 | Invoice office | Use `controlOffice` from `PreziusApplicationAcceptedEvent` v1.4.0 instead of hardcoded `BAZG`. DFEA-4758 rev 393 adds the field to the event, but billing row 7a does not use it yet: **TODO for DFEA-4758** | Resolved (TODO 4758) |
| B10 | NE upload as payment | Applies to all NE invoices | Resolved |
| B11 | Release | Reuse `DFEA_4758_AGREEMENTS` | Resolved |
| B12 | Paid -> READY_FOR_APPROVAL | Paid invoice moves the application to `READY_FOR_APPROVAL` regardless of audit status; approval still requires a completed audit | Resolved |
| B4 | AK5.8 deeplink scope | Only agreement audits (AK5.8 text); application audit -> application invoice, manual audit -> own AUDIT invoice | Resolved |
| B13 | Link back invoice -> application (AK6.6 comment) | Not wanted | Resolved |
| B14 | controlOffice of manual agreement audits | Set by the employee in the create form; only offices of the employee's tenant | Resolved |
| B15 | Correction of AUDIT/APPLICATION invoices | Not correctable (unchanged) | Resolved |
| B16 | Gating of NE upload = PAID (#3 F) | Not gated; no effect for orders (payment not tracked) | Resolved |
| B17 | AK6.2 prefilled default fee editable? | Only the initially created costs can be edited (e.g. 2000 CHF -> x CHF); no positions added/removed. Manual audit invoice: `auditCosts` 0 CHF, feeRubric HALLMARKING | Resolved 2026-11-30 |
| B2 | AK4.10 agreements EMK-wide | Agreements of another tenant's controlOffice still count for order eligibility (certified material / hallmarking at location); covered by DFEA-4758 #11 (no tenant filter) | Resolved 2026-11-30 |
| B3 | AK5.6 document check for application audits | Keep AK5.6: agreement application audits need no upload for the first submission after entering REVIEWING_DOCUMENTS; after an employee requests further documents the existing check applies. Manual audits keep the check. Documents stay in the audit context | Resolved 2026-12-02 |
| B5 | AK6.2 where drafts are edited/released | 3-dot menu of the invoice overview: "Rechnung bearbeiten" (edit the single cost, see D6) and "Rechnung freigeben" (DRAFT -> REQUESTED, confirmation dialog). No invoice detail view for agreement invoices; no manual "Entwurf löschen" (AK6.3) | Resolved 2026-12-02 |
| B1 | AK4.x scope (Prezius Info) | AK4.0, AK4.1.A, AK4.7 and AK4.10 stay on the DFEA-4916 page, but are already covered by DFEA-4758 (AK4.1/4.1.A are also in DFEA-4758 rev 393; AK4.10 via DFEA-4758 #11); no DFEA-4916 rows. AK4.0 is the status diagram, reflected in #3 | Resolved 2026-12-02 |
