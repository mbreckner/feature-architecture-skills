# DFEA-4916 - Impact assessment for v2

Status: assessed, awaiting the user's choices and explicit approval. No v2
architecture outputs have been generated; v1 remains unchanged.

## Baseline and source limitations

The review starts from Ready v1, including its 2026-12-08 synchronization from
Confluence publication revision 86. Original approved sources still contain
DFEA-4916 revision 35 and DFEA-4758 revision 393. These are historical snapshots,
not a claim that the live pages or prerequisite implementations are unchanged.
The user's eleven questions are captured in `sources/additional-context.md`.
Current read-only checkout baselines are recorded in `sources/manifest.json`.

## Component overview

| Component | Business-level change under review | AKs |
|---|---|---|
| #1 - prezius-application-service | Preserve invoice visibility for existing applications when release tracking is introduced. | AK6.6 |
| #2 - prezius-application-ui | Hide unreleased draft invoices without losing existing invoice links. | AK6.6 |
| #3 - prezius-billing-service | Clarify which audits receive invoices, employee permissions, and the draft-edit/release contracts. | AK6.2, AK6.8, AK6.13 |
| #4 - prezius-billing-ui | Apply the same draft permissions as the backend and link invoices back to their applications. | AK6.2, AK6.6, AK6.13 |
| #5 - prezius-audit-service | Show invoice information for eligible audits and preserve an explicit first document submission. | AK5.3, AK5.6, AK6.9 |
| #6 - prezius-audit-ui | Make invoice navigation depend on the linked billable source rather than agreement classification. | AK5.8 |
| #9 - Release / PAMS dependencies | Document actual activation boundaries and any approved change to tenant grants. | AK6.13 |

No changes to the agreed single-cost editing model, correction policy, NE
payment behavior, invoice ownership split, or audit-report exception are
proposed by this review. New event schema/version work is not automatically
required by broadening presentation; reliable historical invoice state may
require additional projection/backfill work depending on the selected option.

## Review of the eleven questions

| User point | Context and recommendation | Alternative / consequence |
|---|---|---|
| 1 - #5G | Generalize employee invoice banners across legal bases only where a process-linked invoice exists or is reliably expected. A null release timestamp alone is not proof of DRAFT. Prioritize PAID over RELEASED over a confirmed draft; deleted/unlinked invoices must not produce draft banners. | Retain agreement-only scope. Generalizing requires a participation/legacy-state rule; previously sent invoices must not become apparent drafts. |
| 2 - #5E | Keep the explicit business-partner submission. In the shared domain eligibility rule, waive the upload requirement only for APPLICATION + AGREEMENT, initial DOCUMENTS_REQUIRED, no explicit document request (`lastRequestedAt == null`), in REVIEWING_DOCUMENTS. Existing status prevents duplicate submission; requests set lastRequestedAt and restore the upload-after-request check. | Persist explicit submission history if future requirements need it. Automatically setting DOCUMENTS_SUBMITTED at date confirmation changes business semantics and can enable starting before the partner submits. MANUAL in the question conflicts with AK5.6 and B3. |
| 3 - #6C | Generalize employee invoice deeplinks to process-linked APPLICATION/AUDIT sources independently of legalBasis. Application audits use applicationId; manual audits use auditCaseId only when process-billed. | Retain agreement-only visibility. Standalone BillableKind.MANUAL invoices do not become audit-linked merely because their free-text reference resembles an audit ID. |
| 4 - #3B / #3D | This is principally #3D; #3B creates application invoice items. V1 is inconsistent: #3A says manual agreement audits, whereas #3D filters only origin MANUAL. Decide explicitly between an AGREEMENT eligibility guard and automatic invoicing of all new manual audits. The conservative recommendation is to retain AK6.8's agreement-only creation scope unless the business expansion is intended. | All new MANUAL audits may receive AUDIT invoices. This extends EMKG/GWG workflow scope and needs confirmation of zero initial costs, HALLMARKING, 30 days, activation, and no duplication of standalone manual invoices. Application audits must still not receive a second audit invoice. |
| 5 - #4B | Reuse employee billing/update for edit and release, with authorization against the invoice office's tenant; not everybody with billing/read and never a business-partner grant. | Separate edit/release permissions are viable but add PAMS/UI/backend scope with no current requirement. Unscoped prezius_@billing_#update means all tenants, not an inferred employee home tenant. |
| 6 - #3C | Specify employee billing/read for the reused positions query and employee billing/update for edit/release, with record-level tenant checks and DRAFT guards. A role-only endpoint annotation is not the complete resource check. | A narrower release-specific permission would require explicit PAMS changes. The prerequisite's unscoped Fachadmin update role conflicts with AK6.13's BAZG-only update cell; this is B19, not an assumption. |
| 7 - internal references | D6 is architecture decision 6: reuse the correction dialog in draft-edit mode; it is not an AK or component number. Keep stable IDs in the decision log, but replace unexplained IDs in the published description with the actual decision and dependency in words. | Retain IDs with a short, self-contained decision legend. |
| 8 - #3C | Include only the added OpenAPI paths and changes to the reused positions path; reuse existing response schemas and short inline request objects. Document role/tenant/state checks and validation/conflict responses. Recommend invoiceVersion on release as well as edit to prevent releasing a draft different from the one reviewed. | Keep release without a version input, accepting that a confirmation may release recently changed costs. Do not copy the full API document or introduce one-use request components. |
| 9 - #2 / #4 | Add invoice-to-application navigation in billing-ui using the existing billableId and APPLICATION kind. Render the application business ID as a link; keep the invoice-document link distinct. This is a requested reversal of B13, not an existing v1 capability. | A navigation-history back link alone does not work when opening billing directly and is not equivalent to a persistent domain backlink. |
| 10 - #3A | Do not persist origin: AuditBilling is for MANUAL audits by invariant. Do not persist legalBasis unless billing needs it for a confirmed rule, filter or historical evidence requirement; eligibility can use the creation event and selected costs/rubric are already billing facts. Remove the duplicated legalBasis line in the published text. | Persist a typed legal-basis snapshot when there is a concrete billing/reporting need; document snapshot semantics and immutability. Do not duplicate origin speculatively. |
| 11 - #9 | No extra flag is necessary for not exposing DRAFT invoices; backend exclusion must always apply. Keep the new timestamp visibility condition limited to draft-capable flows and preserve existing behavior for immediately released types, or backfill old release timestamps before applying a global condition. | A global timestamp condition without backfill hides historical invoice links. A flag postpones that failure but does not fix it. If point 4 expands invoicing to existing EMKG/GWG creation paths, #9's existing claim that everything is reachable only through agreement entry points becomes false. |

## Architecture decisions

Previously agreed D1/D3/D4/D6 remain in force unless a selected option
explicitly changes them. D2 remains superseded. These proposals are not approved.

### D5 - Reliable invoice projection across legal bases (reopened; AK5.3, AK5.8)

**Recommendation:** Keep local invoice information, but make presentation
conditional on actual process-billing participation and preserve historical
released/paid facts. Do not classify every missing timestamp as a draft.

**Alternatives considered:** Query billing for actual invoice availability/state
when resolving audit details/banners; or retain agreement-only scope.

**Rationale / trade-off:** A local projection preserves asynchronous ownership
and avoids a synchronous display dependency, but widening its population needs
an explicit eligibility/legacy-data treatment. A direct billing lookup gives
authoritative availability at the cost of a new runtime/API dependency.

**Decision/status:** Open; scope and legacy treatment require confirmation.

### D7 - First document submission without falsifying submission state (AK5.6)

**Recommendation:** Reuse the existing document-review status and lastRequestedAt
in the shared domain submission guard, so the action calculation and submission
use case stay consistent. Retain the explicit submission transition.

**Alternatives considered:** Add firstSubmittedAt/submission history; initialize
the review as DOCUMENTS_SUBMITTED when confirming/accepting the audit date.

**Rationale / trade-off:** Existing state distinguishes initial required
documents from a later explicit request without a new persisted flag. Automatic
submission changes the actor and timing, while a new field adds migration/state
maintenance without a current business need.

**Decision/status:** Proposed, not approved.

### D8 - AuditBilling classification snapshot (AK6.8)

**Recommendation:** Store neither redundant MANUAL origin nor unused legalBasis.
Keep audit identity in the invoice item's billable reference.

**Alternatives considered:** Persist legalBasis as an immutable billing snapshot
for an explicitly required pricing/reporting use.

**Rationale / trade-off:** Minimal ownership avoids duplicated classifications;
a snapshot is appropriate if billing must independently explain a basis-specific
financial decision later.

**Decision/status:** Proposed, not approved.

### D9 - Backward-compatible business-partner invoice links (AK6.6)

**Recommendation:** Keep existing visibility for immediately released flows;
use release tracking for draft-capable flows. Always exclude drafts in billing.

**Alternatives considered:** Backfill/reconcile historical release timestamps
and then apply one global visibility rule; gate rollout while doing that.

**Rationale / trade-off:** A scoped read rule avoids an otherwise unnecessary
data migration; a global rule is simpler after a verified backfill. Missing
historical data must never silently remove previously available invoice links.

**Decision/status:** Proposed, not approved.

## Business questions

| ID | AK/page | Question | Impact | Status |
|---|---|---|---|---|
| B4 | AK5.8; user points 1/3 | Extend presentation from agreement audits to all process-billed audits, while excluding standalone manual invoices? | Reopens the agreement-only v1 visibility choice and D5's population. | Reopened; broader conditional visibility recommended. |
| B18 | AK6.8; user point 4 | Keep agreement-only automatic audit billing, or bill all new MANUAL audits? If all: do the same cost/rubric/deadline defaults apply, and should activation be gated? | Changes business scope, handler eligibility and release boundaries; does not justify a second invoice for application audits or retroactive linking of free-text manual invoices. | Open; retain current AK scope unless expansion is explicitly confirmed. |
| B19 | AK6.13 vs DFEA-4758 #14; user points 5/6 | Should Fachadmin keep the prerequisite's unscoped billing/update grant (BAZG and NE), or be restricted to BAZG as AK6.13 says? | Existing permission reuse cannot simultaneously mean cross-tenant access and a BAZG-only update matrix. | Open; explicit confirmation needed, no PAMS change assumed. |

B13's negative backlink answer is explicitly challenged by the user; its
replacement will be recorded on approval. The form URLs remain a nonblocking
EMK dependency. No other unrelated v1 decisions are reopened.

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
