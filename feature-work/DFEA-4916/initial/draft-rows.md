# DFEA-4916 - Draft architecture rows (row-by-row review)

Style rules (user, 2026-11-27): do not mention items without change; no code-level details such as component/file names (e.g. `invoices.component`); do not repeat what a prerequisite feature already delivers (e.g. generic deeplink parameters from DFEA-4758 #7b). AUDIT and APPLICATION invoices are not correctable (no change, not mentioned).

Decisions: D1=A, D2 superseded 2026-11-30 (no positions), D3=A, D4=B (no REFUNDED), D5=A, D6=A (reuse ALVA-286 dialog) (see decisions.md).

## #1 prezius-application-service - FF: No - APPROVED 2026-11-27

**A) Consume `PreziusInvoiceCreatedEvent`** (new consumer; new version with `billableReferences`, see #8 C)
- billing publishes this event when a draft invoice is released (DRAFT -> REQUESTED), see #3
- filter `billableReferences` on `billableKind` APPLICATION
- Add nullable field `invoiceSentAt` to `Application`, set from the event
- Provide `invoiceSentAt` in the application details response so `prezius-application-ui` shows the invoice deeplink to business partners only after the invoice was sent (AK6.6)

**B) No change: `MarkApplicationsAsPaidUseCase`**
- existing: `PreziusInvoicePaidEvent` (APPLICATION) -> AWAITING_PAYMENT -> READY_FOR_APPROVAL (`InvoicePaidGuard`), independent of audit status (AK6.5)
- APPROVE still requires `AuditStatusNotPendingGuard` (existing) and Gate FINAL_APPROVAL (DFEA-4758 #2)
- with NE invoice upload processed as payment (#3), NE agreement applications are also marked paid (AK6.14)

**C) No change: cancellation**
- `PreziusInvoiceExpiredEvent` -> cancel application (existing, AK6.4)
- `PreziusApplicationAcceptedEvent` / `PreziusApplicationCanceledEvent` are already published; billing reacts (create draft / delete draft / cancel invoice), see #3 (AK6.1, AK6.7)

## #2 prezius-application-ui - FF: No - APPROVED 2026-11-27

**A) Adapt invoice deeplink "Rechnung" in application details** (AK6.6)
- deeplink from DFEA-4758 #3: `/prezius-billing/views/invoices?billableKind=APPLICATION&billableId=<applicationId>` (already gated by `DFEA_4758_AGREEMENTS`)
- EMK employees: show the link once the application was accepted (billing then creates the DRAFT invoice); not for DELETION applications (no invoice)
- business partners: show the link only if `invoiceSentAt` is set (#1), i.e. from INVOICE SENT
- applies to all application types (mark/licence invoices are released immediately, so their behaviour does not change)
- no link back from invoice to application (decided 2026-11-27)

## #3 prezius-billing-service - FF: No - APPROVED 2026-11-27, changed 2026-11-30 (AK6.2), changed 2026-12-02 (B5/D6, RE-APPROVED 2026-12-02)

**A) Extend domain model**
- Add `InvoiceStatus.DRAFT`; transitions DRAFT -> REQUESTED (release) and DRAFT -> deleted (physical delete of invoice and items). Cancelling a PAID invoice stays `CANCELED` with ZKP5 correction
- Add `BillableKind.AUDIT` and new Billing subtype `AuditBilling` (discriminator AUDIT, `BillingType.AUDIT` -> `BillableKind.AUDIT`)
- `AuditBilling` has a single cost field `auditCosts` (feeRubric HALLMARKING), initially 0 CHF
- `registrationCosts` (`ApplicationBilling`) and `auditCosts` (`AuditBilling`) can only be changed while the invoice is DRAFT; totals and VAT are recalculated
- `paymentDueOn` stays null for DRAFT and is set on release (30 days for agreements); expiry and payment-reminder queries use `paymentDueOn`, so they ignore drafts without change

**B) Adapt `CreateInvoiceItemForApplicationUseCase`** (trigger `PreziusApplicationAcceptedEvent` v1.4.0)
- set invoice office from `controlOffice` instead of hardcoded BAZG (TODO DFEA-4758 #7a)
- AGREEMENT_TYPE_ONE / AGREEMENT_TYPE_TWO / AGREEMENT_MATERIAL_PREINSPECTION: create invoice with status DRAFT (costs from DFEA-4758 #7a); no SAP command and no `PreziusInvoiceCreatedEvent` yet
- other types: unchanged (REQUESTED + immediate publishing)

**C) New functionality: draft invoice handling** (AK6.2, D6) - use cases need to be defined
- provide the single editable position of a DRAFT APPLICATION / AUDIT invoice (fee rubric, cost without/with VAT) for the edit dialog (#4 B): extend the invoice positions query introduced by ALVA-286 to these invoices
- edit the initially created costs of a DRAFT invoice (`registrationCosts` / `auditCosts`); no positions are added or removed
- release a DRAFT: DRAFT -> REQUESTED, set `paymentDueOn`, publish `PreziusInvoiceCreatedEvent`, send SAP command (BAZG only, existing `PublishSalesOrderCommandService`)
- delete a DRAFT invoice: only triggered by #3 D / #3 E, no UI action (AK6.3)

**D) New functionality: manual audit invoices** (AK6.8, AK5.9) - use cases need to be defined
- consume new `PreziusAuditCaseCreatedEvent` (origin MANUAL, legalBasis AGREEMENT): take `businessPartnerId` and `controlOffice` from the event, create DRAFT invoice with `AuditBilling` (`billableId` = auditCaseId, `auditCosts` = 0 CHF)
- consume new `PreziusAuditCaseDeletedEvent`: delete the DRAFT invoice
- consume existing `PreziusAuditCaseCanceledEvent` (MANUAL): DRAFT -> delete, otherwise cancel invoice (existing cancel logic)

**E) Adapt cancellation on `PreziusApplicationCanceledEvent`** (AK6.7)
- DRAFT -> delete; REQUESTED / SALES_ORDER_CREATED -> cancel; PAID -> cancel with ZKP5 correction (existing)

**F) Adapt NE invoice upload `FinishInvoicingHandler.processInvoiceUploaded`** (AK6.14)
- for invoices of NE offices (CDFC) an uploaded invoice document is processed as payment: status PAID, publish `PreziusInvoicePaidEvent`; applies to all NE invoices

**G) Adapt search `GET /ui-api/invoices`** (AK6.11, AK6.12)
- filter by status DRAFT and `billableKind` AUDIT
- business partners never see DRAFT invoices
- tenant authorization stays `office.tenant` based (works once office = `controlOffice`)


## #4 prezius-billing-ui - FF: No - APPROVED 2026-11-27, changed 2026-11-30 (AK6.2), changed 2026-12-02 (B5/D6, RE-APPROVED 2026-12-02)

**A) Adapt invoice overview `/prezius-billing/views/invoices`**
- add status DRAFT ("Entwurf") to status filter and labels (AK6.11)
- add AUDIT ("Audit") to service filter (`billableKind`) and labels (AK6.11)
- show the reference ID (`billableBusinessId` of application / audit case) to business partners (AK6.12)

**B) New functionality: complete and release DRAFT invoices in the 3-dot menu of the invoice overview** (AK6.2, B5, D6)
- actions only for DRAFT invoices and roles per AK6.13; no invoice detail view for agreement invoices
- action "Rechnung bearbeiten": opens the dialog "Rechnungspositionen korrigieren" (ALVA-286) in an edit-draft mode - single position with read-only fee rubric, editable amount, VAT and total recalculated, adding/removing positions hidden; saves via #3 C
- action "Rechnung freigeben" (working label): confirmation dialog (existing confirmation dialog pattern with new texts), then releases the invoice via #3 C (DRAFT -> SENT)
- no manual "Entwurf löschen": drafts are only deleted on application cancellation or manual audit deletion/cancellation (AK6.3)

## #5 prezius-audit-service - FF: No - APPROVED 2026-11-27, changed 2026-12-02 (B3, RE-APPROVED 2026-12-02)

**A) Extend domain model**
- Add nullable fields `invoiceSentAt` and `invoicePaidAt` to `AuditCase`, set from the invoice events (see F); no migration default
- no invoice status is stored in audit-scs (banner see G)
- `invoicePaidAt` also fulfils AK6.9 (payment info in the audit)

**B) Adapt `CreateManualAuditCaseUseCase`** (AK5.2)
- Add input `controlOffice` to the request body of the manual audit creation (set by the employee in the form, #6)
- legalBasis AGREEMENT: only business partners holding an agreement (AGREEMENT_TYPE_ONE, AGREEMENT_TYPE_TWO, AGREEMENT_MATERIAL_PREINSPECTION) are eligible; EMKG/GWG keep their existing licence types (refines DFEA-4758 #5)
- publish new `PreziusAuditCaseCreatedEvent` with `auditCaseId`, `origin`, `legalBasis`, `businessPartnerId`, `controlOffice` (D3, AK6.8)

**C) Adapt `DeleteAuditCaseUseCase`** (AK5.9)
- publish new `PreziusAuditCaseDeletedEvent` (D3), so billing deletes the DRAFT invoice

**D) Adapt `CloseAuditCaseUseCase`** (AK5.7)
- legalBasis AGREEMENT (manual and application audits) can be closed without uploaded report

**E) Adapt `SubmitAuditDocumentsUseCase`** (AK5.6, B3)
- application audits with legalBasis AGREEMENT: the first submission after entering REVIEWING_DOCUMENTS needs no uploaded document (documents may already be part of the application)
- after an employee requests further documents, the existing upload check applies again
- manual audits keep the check (upload under "Nachweise" required)

**F) Consume `PreziusInvoiceCreatedEvent` and `PreziusInvoicePaidEvent`** (new consumers, D5, AK5.3, AK6.9; new versions with `billableReferences` / `BillableKind.AUDIT`, see #8)
- `billableKind` AUDIT: match `billableId` = auditCaseId (manual audits)
- `billableKind` APPLICATION: match application audit cases by `applicationId`
- set `invoiceSentAt` / `invoicePaidAt`; audit status does not change (AK6.9)

**G) Adapt `ResolveInfoBannerUseCase`** (AK5.3)
- add new banner keys INVOICE_DRAFT, INVOICE_SENT, INVOICE_PAID for EMK employees, legalBasis AGREEMENT, in all statuses, in addition to the existing banners
- no `invoiceSentAt` -> INVOICE_DRAFT; `invoiceSentAt` -> INVOICE_SENT; `invoicePaidAt` -> INVOICE_PAID
- TODO (manual): update Confluence page "ResolveInfoBannerUseCase"

## #6 prezius-audit-ui - FF: Yes (section A, see #9) - APPROVED 2026-11-27

**A) Adapt dialog "Audit anlegen"** (AK5.2)
- for employees with role `agreement-auditcase` (DFEA-4758 #5): audit type "Audit Vereinbarungen" is prefilled read-only
- business partner dropdown limited to agreement holders (#5 B)
- new field `controlOffice`: only offices of the employee's tenant are selectable

**B) Show new invoice banners** (AK5.3)
- texts and colors for INVOICE_DRAFT (yellow: "Rechnungsentwurf liegt vor. Bitte Rechnung ergänzen und freigeben"), INVOICE_SENT (blue: "Rechnung versendet. Zahlungseingang ausstehend.") and INVOICE_PAID (blue: "Rechnung wurde bezahlt."), see #5 G

**C) Add invoice deeplink "Rechnung" to audit details** (AK5.8)
- only for agreement audits, EMK employees only
- application audit: `billableKind=APPLICATION&billableId=<applicationId>` (invoice of the application)
- manual audit: `billableKind=AUDIT&billableId=<auditCaseId>`

## #8 Kafka events - FF: No - APPROVED 2026-11-27

(`1.x` = next version, determined during implementation)

**A) New events** (producer `prezius-audit-service`, consumer `prezius-billing-service`)
- `PreziusAuditCaseCreatedEvent` 1.0.0: `auditCaseId`, `origin`, `legalBasis`, `businessPartnerId`, `controlOffice` (#5 B)
- `PreziusAuditCaseDeletedEvent` 1.0.0: `auditCaseId` (#5 C)
- migration: new events, no compatibility steps; billing consumes from 1.0.0
- new consumer of existing `PreziusAuditCaseCanceledEvent`: `prezius-billing-service` (#3 D)

**B) Extend enum `BillableKind` by AUDIT**
- `PreziusInvoicePaidEvent` 1.x (consumers application-scs, audit-scs new)
- `PreziusInvoiceExpiredEvent` 1.x (consumer application-scs)
- `PreziusInvoiceDocumentUploadedEvent` 1.x (consumer application-scs)
- migration: compatibilityMode BACKWARD (as when REGISTRATION/MANUAL were added in 1.1.0) -> consumers update first, then the producer (billing) publishes the new version; billing must not create AUDIT invoices before all consumers are updated (ensured by `DFEA_4758_AGREEMENTS`)

**C) Extend `PreziusInvoiceCreatedEvent` 1.x**
- add `billableReferences` (`billableId`, `billableKind` incl. AUDIT), same structure as `PreziusInvoicePaidEvent`; published on release for DRAFT invoices (#3 C)
- migration: compatibilityMode FORWARD (new field, as in 1.3.0/1.5.0) -> producer (billing) updates first, then consumers: input-scs (existing, #7a); application-scs (#1 A) and audit-scs (#5 F) are new consumers and start directly with 1.x

## (PAMS) - dropped 2026-11-27
No PAMS changes: AK6.13 uses the existing billing update role with tenant scope; fachadmin scope and `agreement-auditcase` roles are handled in DFEA-4758 #14.

## #9 Release - FF: Yes - APPROVED 2026-11-27

Feature flag `DFEA_4758_AGREEMENTS` (reused, defined in DFEA-4758 #16)
- `prezius-audit-ui`: gate section A of row #6 (audit type "Audit Vereinbarungen" in dialog "Audit anlegen")
- all other changes are only reachable via agreement applications (gated by DFEA-4758 #3 C/D) or manual agreement audits; no further flag interpreters
- active on deployment (not gated): #3 F (NE upload = payment for all NE invoices) and #2 (business partners see the invoice deeplink only from SENT)
- deployment order per #8: consumers before billing publishes AUDIT (#8 B); billing before InvoiceCreated consumers (#8 C)

- #3 F is not gated: NE order/manual invoices will also become PAID on upload, without further effect (orders do not track payment) - decided 2026-11-27

## Manual documentation TODOs (for the user)
- Update Confluence page "ResolveInfoBannerUseCase" (#5 G)

## #7a prezius-input-service - FF: No - APPROVED 2026-11-27

**A) Consume new Kafka event versions**
- `PreziusInvoiceCreatedEvent`: new version with `BillableKind.AUDIT` (see #8); consumer has to update before billing publishes AUDIT invoices

## #7b prezius-input-ui - FF: No - APPROVED 2026-11-27, changed 2026-12-02 (B3 note removed, RE-APPROVED 2026-12-02)

**A) Extend audit document view for legalBasis AGREEMENT** (AK5.6)
- add AGREEMENT to `LegalBasis` (form link is resolved by the `legalBasis` query parameter from audit-ui)
- add form download label and URLs (DE/FR/IT/EN) for "Audit Vereinbarungen"; URLs still to be provided by EMK

