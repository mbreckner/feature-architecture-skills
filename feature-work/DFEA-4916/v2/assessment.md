# DFEA-4916 - Impact assessment for v2

Status: scope explicitly approved by the user on 2026-12-08, including the
accepted per-basis activation block for the open fee-rubric question. Sources
have been checked locally; v1 is unchanged.

## Baseline and source limitations

The review starts from Ready v1, including its 2026-12-08 synchronization from
Confluence publication revision 86. Original approved sources still contain
DFEA-4916 revision 35 and DFEA-4758 revision 393. These are historical snapshots,
not a claim that the live pages or prerequisite implementations are unchanged.
The user's eleven questions are captured in `sources/additional-context.md`.
Current read-only checkout baselines are recorded in `sources/manifest.json`.
Four use-case pages linked by the published v1 were additionally captured:
update draft costs revision 7, release draft revision 4, create audit invoice
revision 6 and submit audit documents revision 13, with their current diagrams.

## Component overview

| Component | Business-level change under review | AKs |
|---|---|---|
| #1 - prezius-application-service | Preserve invoice visibility for existing applications when release tracking is introduced. | AK6.6 |
| #2 - prezius-application-ui | Hide unreleased draft invoices without losing existing invoice links. | AK6.6 |
| #3 - prezius-billing-service | Bill new manual audits across legal bases when enabled, provide authoritative invoice information, and enforce draft permissions and version checks. | AK5.3, AK5.8, AK6.2, AK6.8, AK6.13 |
| #4 - prezius-billing-ui | Apply the same draft permissions as the backend and link invoices back to their applications. | AK6.2, AK6.6, AK6.13 |
| #5 - prezius-audit-service | Read actual invoice information from billing and preserve an explicit first document submission. | AK5.3, AK5.6, AK6.9 |
| #6 - prezius-audit-ui | Make invoice navigation depend on the linked billable source rather than agreement classification. | AK5.8 |
| #9 - Release | Gate expanded automatic audit billing and prevent activation for unresolved fee-rubric mappings. | AK6.8 |
| #10 - PAMS | Reuse existing billing permissions with Fachadmin write access restricted to BAZG. | AK6.13 |

The single-cost editing model, correction policy, NE payment behavior, invoice
ownership split and agreement audit-report exception remain unchanged.
Audit-side invoice projection and its proposed invoice-event consumers are
removed in favor of a live billing read. The new lookup is scoped functionality
whose detailed use-case/API definition must be prepared; do not invent its
route or a second invoice ownership model.

## Review of the eleven questions

| User point | Agreed direction | Context / consequence |
|---|---|---|
| 1 - #5G | Resolve actual invoice state from billing for employee banners, independent of legalBasis. | No invoice means no invoice banner; CANCELED is not DRAFT/RELEASED/PAID. Lookup failure is explicitly unavailable, not absence or a fabricated draft. |
| 2 - #5E | Keep explicit business-partner submission. Waive the initial upload check in the shared eligibility rule only for APPLICATION + AGREEMENT, DOCUMENTS_REQUIRED, REVIEWING_DOCUMENTS, `lastRequestedAt == null`. | Submitted status blocks repeats; an employee request restores the upload-after-request check. MANUAL keeps the check; no new persisted first-submission field. |
| 3 - #6C | Show employee invoice deeplinks for actual APPLICATION/AUDIT matches across legal bases. | Application audits use applicationId; manual audits use auditCaseId. Standalone MANUAL invoices remain outside this relationship. |
| 4 - #3B / #3D | All new MANUAL audits may create AUDIT drafts, subject to the feature flag and an enabled, approved rubric mapping. | This extends AK6.8's agreement-only scope. Initial cost CHF 0 and 30 days remain; the rubric is open under B20. No second application-audit invoice and no retroactive linking. |
| 5 - #4B | Employee billing/update permits editing and releasing DRAFT invoices within explicitly granted invoice tenants. | No BP-scoped mutations and no separate release role. Unscoped update means all tenants; Fachadmin is explicitly restricted to BAZG. |
| 6 - #3C | Employee billing/read for positions; billing/update for both versioned mutations; invoice-level tenant/state checks. | New #10 records the PAMS prerequisite override: Fachadmin read BOTH/update BAZG, expert BAZG, NE admin NE. The new audit-to-billing read uses an authenticated service client, after audit authorization. |
| 7 - internal references | Use self-contained published wording; retain IDs only in the local decision log. | The correction-dialog reuse and ALVA-286 dependency remain, without unexplained D6 references in the architecture column. |
| 8 - #3C | Add OpenAPI fragments for the defined new draft endpoints; short inline request objects and invoiceVersion on edit and release. | Reuse the prerequisite's positions response contract; new lookup functionality is explicitly scoped for detailed definition rather than assigning an unapproved route/schema. |
| 9 - #2 / #4 | Add invoice-to-application navigation in billing-ui using the existing APPLICATION billable reference. | Supersedes B13. The existing document link remains separate; no persisted back URL or new application endpoint. |
| 10 - #3A | AuditBilling stores neither origin nor legalBasis. | Select financial configuration from event legalBasis transiently; persist selected rubric/costs. Remove the duplicated legalBasis line. |
| 11 - #9 | Keep visibility protection ungated and backward compatible for immediately released applications. Expanded automatic MANUAL billing is flagged in billing and independently disabled for unresolved mappings. | Backend draft exclusion always applies. No timestamp backfill is required for retained immediate-flow visibility; the old agreement-only reachability claim is removed. |

## Architecture decisions

Previously agreed D1/D3/D4/D6 remain, with D1's manual-audit population expanded
as explicitly approved. D2 remains superseded. The user approved D5/D7-D9 in
the selection form and confirmed the visible B20 deferral in a second form.

### D5 - Authoritative invoice lookup for audits (AK5.3, AK5.8, AK6.9)

**Decision:** Audit reads actual invoice availability/state synchronously from
billing by billable reference after employee audit authorization. Remove the
planned audit timestamp fields and invoice-created/paid consumers. Application
keeps its event-based release/payment information.

**Alternatives considered:** V1's local event projection and derived DRAFT;
additional draft events; agreement-only display.

**Rationale / trade-off:** Actual lookup avoids false drafts, missing historical
timestamps and an additional audit-side financial projection. It adds a read
dependency, an authenticated client/API capability and explicit unavailable
handling; errors must not become success-shaped "no invoice" responses.

**Decision/status:** Agreed 2026-12-08; supersedes the audit part of D5.

### D7 - First document submission without falsifying submission state (AK5.6)

**Decision:** Reuse the existing document-review status and lastRequestedAt
in the shared domain submission guard, so the action calculation and submission
use case stay consistent. Retain the explicit submission transition.

**Alternatives considered:** Add firstSubmittedAt/submission history; initialize
the review as DOCUMENTS_SUBMITTED when confirming/accepting the audit date.

**Rationale / trade-off:** Existing state distinguishes initial required
documents from a later explicit request without a new persisted flag. Automatic
submission changes the actor and timing, while a new field adds migration/state
maintenance without a current business need.

**Decision/status:** Agreed 2026-12-08.

### D8 - AuditBilling classification snapshot (AK6.8)

**Decision:** Store neither redundant MANUAL origin nor unused legalBasis.
Keep audit identity in the invoice item's billable reference.

**Alternatives considered:** Persist legalBasis as an immutable billing snapshot
for an explicitly required pricing/reporting use.

**Rationale / trade-off:** Minimal ownership avoids duplicated classifications;
a snapshot is appropriate if billing must independently explain a basis-specific
financial decision later.

**Decision/status:** Agreed 2026-12-08.

### D9 - Backward-compatible business-partner invoice links (AK6.6)

**Decision:** Keep existing visibility for immediately released flows;
use release tracking for draft-capable flows. Always exclude drafts in billing.

**Alternatives considered:** Backfill/reconcile historical release timestamps
and then apply one global visibility rule; gate rollout while doing that.

**Rationale / trade-off:** A scoped read rule avoids an otherwise unnecessary
data migration; a global rule is simpler after a verified backfill. Missing
historical data must never silently remove previously available invoice links.

**Decision/status:** Agreed 2026-12-08.

## Business questions

| ID | AK/page | Question | Impact / agreed treatment | Owner / status |
|---|---|---|---|---|
| B20 | AK6.8; user point 4 | Which FeeRubric applies to automatic MANUAL-audit invoices per legalBasis? | Do not assume HALLMARKING or an application fee. Each unresolved mapping keeps automatic billing for that basis disabled, even with DFEA_4758_AGREEMENTS enabled. No fallback or double billing. | EMK business/product owner; explicitly deferred 2026-12-08, accepted in v2. |

B4 is resolved for all actually linked invoices; B13 is reversed in favor of
the backlink; B18 is resolved for all new MANUAL audits with the accepted B20
activation dependency; B19 is resolved as read BOTH/update BAZG for Fachadmin.
The form URLs remain a nonblocking EMK dependency. No unrelated v1 decisions
are reopened.

## Evidence checked

- Saved AK5.3/5.6/5.8 and AK6.6/6.8/6.13, v1 architecture sections #2-#6/#9,
  and DFEA-4758 revision 393's PAMS row #14.
- AuditCase.canSubmitAuditDocuments(), confirmAuditDate(), requestDocuments()
  and submitAuditDocuments(); AuditDocumentReview.createRequired() and
  requestDocuments(); SubmitDocumentsForReviewHandler; existing submission
  tests and the available-action/infobanner calculations.
- Billing search/cancel/manual-invoice controllers, InvoiceItem,
  SearchInvoicesResponseMapper, OpenAPI request and response conventions,
  and CreateInvoiceItemForApplicationHandler's DELETION exclusion.
- PreziusAuthorizationService: tenant-scoped grants and unrestricted grants
  have different semantics. The existing coarse cancellation annotation is
  not evidence of record-level tenant enforcement.
- Application UI's existing application-detail route supports navigation by
  application identity. No new application endpoint or persisted back URL is
  needed for the requested backlink.
- The newly captured update-cost page still calls its amount input
  `newCostsNoVat`; its input table needs the agreed positions-list update.
  The release page already lists invoiceVersion and allowedTenants.
- The audit-invoice creation page requires auditCaseBusinessId, but v1's event
  sketch omitted it. Include that identifier in the new event reference so
  the agreed business-reference column can be populated; this is input
  alignment, not an additional billing or ownership decision. Its diagram's
  ApplicationBilling label must be corrected to AuditBilling.
- The submit-documents page and diagram use the same domain eligibility
  method as the code, confirming that the exemption belongs in the shared
  guard rather than automatic scheduling-side submission.
