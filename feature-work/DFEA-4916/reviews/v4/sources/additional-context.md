# Additional User Context — DFEA-4916

## 2026-11-27 — Initial workflow request (clarifies scope & prerequisites; raises open architecture decision D1)

- **Prerequisite relationship to DFEA-4758 (clarifies baseline):**
  `DFEA-4916` is Part 2 of [DFEA-4758 — EMK - Marken / Bewilligungen – Gesuche für Vereinbarungen](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758+EMK+-+Marken+Bewilligungen+%E2%80%93+Gesuche+f%C3%BCr+Vereinbarungen) (captured at Confluence revision 393). Changes specified in `DFEA-4758` are **not yet implemented in code** and must be treated as the planned Part-1 baseline on top of which `DFEA-4916` builds (neither re-implementing `DFEA-4758` scope unnecessarily nor assuming `DFEA-4758` already exists in the inspected Git checkouts).
- **Requested workflow step:**
  Do not generate the architecture diagram yet. Provide a first draft of the feature architecture table, surface open business and architecture questions, and ask about decisions to be taken before creating a versioned artifact.
- **Explicit open architecture question raised by user (tracked as `D1`):**
  `ManualAuditCase`s (for agreements) now trigger invoice creation in `prezius-billing-scs`, whereas `ApplicationAuditCase`s are billed via the parent application's invoice (which starts in a new `DRAFT` status so EMK employees can add custom/audit costs before release). Consequently, audit cases reference two kinds of invoices: `billableKind = APPLICATION` for `ApplicationAuditCase` and another kind for `ManualAuditCase`. Should `prezius-billing-scs` introduce a new `BillableKind.AUDIT`, or is there a better alternative?

## 2026-12-02 — Answers to B3 and B5 (clarify AK5.6 and AK6.2; no override)

- **B3 (AK5.6) — clarifies:** The AK part is kept: "Für Gesuch-Audits: Es muss nicht geprüft werden, ob der GP bereits Dokumente hochgeladen hat, da dies ggf. bereits im Gesuch geschieht. Der GP kann somit sein Audit auch direkt einreichen. Für manuelle Audits: die Prüfung, ob ein Dokument unter "Nachweise" hochgeladen wurde, bleibt bestehen." Follow-up: there is still an audit context for documents in input-scs, and an employee can still request more files from the GP; only when the status initially changes to REVIEWING_DOCUMENTS is no upload required.
- **B5 (AK6.2) — clarifies:** The 3-dot menu of the invoice overview gets "Rechnung bearbeiten" (update the cost of the single position; reuse the "Rechnung korrigieren" dialog where sensible, otherwise a new one) and "Rechnung freigeben" (working label; DRAFT -> REQUESTED, sends the invoice to Pajar etc.). There will be no detail view for agreement invoices; nothing additional to do.
- **Follow-up decisions (question form):** D6 = A (reuse the ALVA-286 dialog "Rechnungspositionen korrigieren" in an edit-draft mode); the manual action "Entwurf löschen" is dropped (drafts are deleted only via events, AK6.3).

## 2026-12-02 — Answer to B1 (clarifies AK4.x scope; no override)

- User: "AK4.0 stays, AK4.1.A stays (but is already implemented in DFEA-4758), AK4.7 stays (also already implemented), AK4.10 stays".
- Interpretation recorded by the coordinator: the AK4.x items remain on the DFEA-4916 page but need no DFEA-4916 architecture rows. AK4.1/4.1.A are part of DFEA-4758 rev 393 (AK4.1 was not mentioned by the user and is treated like AK4.1.A). AK4.7 is covered by DFEA-4758 per the user. AK4.10 is covered by DFEA-4758 #11 (B2). AK4.0 is the status diagram reflected in row #3.

## 2026-12-08 - Review request for v2 (not approval)

The user requests evaluation, options and contextual confirmation of the
following eleven questions about v1. Any agreed changes must create a new v2,
not modify v1. The questions reopen scope and design choices; they are not
blanket approval of the recommendations.

1. #5G: "New banner keys for EMK employees, legalBasis AGREEMENT, in all statuses, in addition to the existing banners: INVOICE_DRAFT (no invoiceReleasedAt), INVOICE_RELEASED (invoiceReleasedAt set), INVOICE_PAID (invoicePaidAt set)" - should this apply to any auditCase independent of legalBasis?
2. #5E: How to find out that it is the first submission? Could a documentReview with status DOCUMENTS_SUBMITTED be set in ConfirmAuditDateUseCase, probably in AuditDocumentReview.createNew() when legalBasis is AGREEMENT and origin is MANUAL, or is handling it in SubmitAuditDocumentsUseCase better?
3. #6C: Why only legalBasis AGREEMENT? Invoices are now connected to every auditCase, except MANUAL invoices for EMKG and GWG.
4. #3B: Why only legalBasis AGREEMENT? Should an InvoiceItem always be created when origin=MANUAL, including AuditCases with EMKG and GWG?
5. #4B: Specify the exact roles instead of only "roles per AK6.13". Can the existing role prezius_@billing_#update be reused so everybody with the permission can edit and release a DRAFT invoice within its tenant?
6. #3C: Define the needed roles for the new endpoints.
7. Generally: What do references such as D6 mean, for example in #3C?
8. #3C: Add OpenAPI specifications for new endpoints, only the paths and any genuinely new schemas. Prefer short inline request objects to excessive schemas.
9. #2: The user explicitly wants the invoice-to-application backlink, contrary to "No link back from the invoice to the application".
10. #3A: Does AuditBilling need to persist legalBasis and origin?
11. #9: Should the business-partner invoice-link rule be feature-flagged, or can it remain ungated because DRAFT invoices are already gated?

### Baseline and authority

- The starting output is immutable `v1/DFEA-4916-architecture.html`, synchronized
  from Confluence publication revision 86 on 2026-12-08. Its provenance and
  SHA-256 are recorded in v1's changes/history. That synchronization intentionally
  preserved the questions and did not update the older approved input snapshots.
- The inherited original requirements snapshot is feature-page revision 35,
  with DFEA-4758 revision 393 as the documented prerequisite. These saved pages
  are reused; this review does not claim a fresh Confluence fetch or newer AKs.
- The backlink request supersedes B13 if approved for v2. Questions 1/3 reopen
  B4's agreement-only visibility scope; question 4 may extend AK6.8 rather than
  merely correct wording. No implementation status is inferred from planned
  feature architecture.

## 2026-12-08 - User selections and explicit v2 approval

The user submitted the review form with `approve_v2=true` and:

- `audit_invoice_presentation=billing-lookup`: use billing's actual invoice
  availability/state across legal bases, replacing the audit-side invoice
  timestamp projection and the proposed invoice-event consumers. Application
  release tracking is not removed by this choice.
- `first_document_submission=existing-state-guard`: keep explicit submission;
  use existing review status and lastRequestedAt for the initial
  APPLICATION + AGREEMENT exemption. No automatic submission at confirmation.
- `manual_audit_invoice_scope`: "All all new MANUAL audits, but feeRubric
  HALLMARKING is probably not correct in this case, keep question open which
  fee to use". This extends automatic billing beyond AK6.8's agreement-only
  wording. No new rubric mapping is approved.
- `draft_permissions=reuse-bazg-fachadmin`: reuse billing/read and
  billing/update; Fachadmin update restricted to BAZG, not the prerequisite's
  planned unscoped update grant.
- `published_decision_references=self-contained`.
- `openapi_contracts=inline-version-both`: short inline request objects and
  optimistic invoiceVersion for both update and release.
- `invoice_application_backlink=true`.
- `audit_billing_metadata=neither`.
- `invoice_link_rollout=ungated-compatible`: no extra visibility flag; retain
  compatibility for immediately released/historical application invoices.
- `expanded_manual_billing_activation=reuse-flag-backend`: gate expanded
  automatic MANUAL-audit creation with DFEA_4758_AGREEMENTS in billing.

### Explicit fee-rubric deferral

The coordinator explained that per-basis automatic invoicing must remain
disabled until a mapping is approved/configured, even with the shared flag on;
there is no fallback rubric, no inferred link to standalone MANUAL invoices,
and no claim that unresolved billing is ready to activate. Initial cost CHF 0
and 30 days were retained unless changed.

The user confirmed:

- `unresolved_rubric_scope`: "keep as open business question".
- `deferral_treatment=per-basis-activation-block`.
- `fee_decision_owner=EMK business/product owner`.
- `confirm_v2_with_deferral=true`.

Record the rubric as open without assigning a newly approved rubric to any
manual-audit basis. Unresolved basis mappings block the corresponding
automatic-invoicing activation. This does not reopen the independently
defined application fees from DFEA-4758 or authorize invented fee values.
The user accepts this visible dependency in architecture v2.

## 2026-12-08 - Resume after interruption

The user asked to continue from the interrupted task. The preceding v2
approval and explicit fee-rubric deferral remain the authority. Continue from
captured local sources without further authenticated Confluence calls; no
additional feature scope or fee-rubric answer was supplied.
