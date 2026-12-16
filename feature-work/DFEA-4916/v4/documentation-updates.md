# DFEA-4916 - Manual documentation updates for v4

These are the B20 updates against [approved v3](../v3/).
Unchanged [v3 documentation actions](../v3/documentation-updates.md) remain
applicable. No linked page or application code was modified.

| FA point | Confluence page | Exact part to update | Required change |
|---|---|---|---|
| #3A | [Billing domain model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/661648333) | AuditBilling fields, initialization and financial invariants | Retain legalBasis from the audit-created event, using EMKG/GWG/AGREEMENT. MANUAL remains the subtype invariant; do not add origin. auditFeeRubric starts null in DRAFT and is selected by MA. |
| #3A/#3C | [Invoice status diagram](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1198614792) | DRAFT -> REQUESTED guard | For AUDIT require retained legalBasis and a saved rubric from its allowed list, in addition to the existing employee billing/update, invoice-tenant and invoiceVersion guards. Missing/disallowed selection must not publish an invoice event, SAP command or notification. No new status or transition; APPLICATION behavior stays unchanged. |
| #3A/#3D/#9A | [Billing domain model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/661648333), [Create invoice item for auditCase](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056946719) | Allowed-rubric configuration keyed by retained legalBasis | Replace the one-rubric automatic mapping with the three allowed lists below. Validate explicitly enabled configuration; do not invent a default or infer a choice from the application or business-partner licence. Creation can produce an unassigned draft. |
| #3C | [Billing use cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/786624546) | Existing ALVA-286 GET /ui-api/invoices/{invoiceId}/positions query and response | For DRAFT AUDIT return nullable feeRubric plus allowedFeeRubrics on the existing single position, resolved from retained legalBasis. Keep positionId = billing ID, amounts, existing response shape, employee billing/read and invoice-tenant authorization. APPLICATION reads remain compatible; BP reads still exclude drafts. |
| #3C | [Update draft invoice costs](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056957384/Update+draft+invoice+costs) | updatedPositions input and validation/update flow | AUDIT entries require positionId, costNoVat and feeRubric. Match by billing ID, not rubric; validate the rubric against stored legalBasis and the configured allowed list. Save cost and rubric together under invoiceVersion and recalculate VAT/item/invoice totals. APPLICATION retains positionId/costNoVat and omits feeRubric. Keep one position, no add/remove. |
| #3C | [Release draft invoice](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056977662/Release+draft+invoice) | Release guard, failure outcome and SAP output | Revalidate the saved AUDIT rubric/context server-side before DRAFT -> REQUESTED. The request still contains invoiceVersion only; clients cannot bypass selection by direct release. Missing context/selection or a disallowed rubric leaves the invoice unreleased. Successful BAZG SAP publication uses the selected rubric's material number. Keep audit payment due at 30 days, existing events/notification and APPLICATION handling. |
| #3D | [Create invoice item for auditCase](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/2056946719/Create+invoice+item+for+auditCase) | Input handling and AuditBilling creation node | The existing legalBasis input is now retained instead of used only transiently. New enabled MANUAL audits across EMKG/GWG/AGREEMENT create AuditBilling with auditCosts CHF 0 and auditFeeRubric null. A selected employee rubric is not a creation prerequisite. Keep BP/office/reference handling and billing-created output; no invoice-created/SAP/notification before release. Cancellation/deletion flow stays unchanged. |
| #4B | [DFEA-4916](https://confluence.bit.admin.ch/spaces/EMK/pages/1836665196) | AK6.2/AK6.8 cost-edit dialog and release action | In the existing "Rechnungspositionen korrigieren" edit-draft mode, add a required AUDIT selector using the position's allowedFeeRubrics and existing labels. Offer four EMKG choices and the agreed single GWG/AGREEMENT choices; singleton selection is not automatically assigned. Save with the cost change and keep release unavailable until a valid rubric is saved. Preserve APPLICATION read-only rubric, separate release confirmation, role/tenant rules and hidden add/remove controls. |
| #5A | [Audit domain model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582841936) | Invoice-milestone description | Remove only the obsolete unresolved fee-mapping activation reference. Point to retained flag/explicit creation activation in #9A. No new audit field, API, consumer, banner or status behavior. |
| #9A | [DFEA-4916](https://confluence.bit.admin.ch/spaces/EMK/pages/1836665196), [DFEA-4758](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809) | Automatic-audit billing activation and deployment prerequisites | Retain DFEA_4758_AGREEMENTS and explicit per-basis activation with valid allowed lists. Deploy legal-basis storage, AUDIT read/edit/release validation and the updated dialog before enabling creation. Missing employee choice blocks release, not creation. Keep privacy, existing reads and cleanup independent of the creation flag; no new interpreter or event rollout. |
| Output-only cleanup | [DFEA-4916](https://confluence.bit.admin.ch/spaces/EMK/pages/1836665196) | Architecture-cell detail sections after Dependencies and documentation | Remove the complete Open technical architecture points, Resolved business clarification and documentation, and Acceptance-criteria mapping sections, including their lists/table. Keep the numbered B20 rules, legal-basis options, normal release validation and APPLICATION compatibility. Mirror the deletions and #3A/#9A wording corrections in changed-sections.md; there are no existing AUDIT invoices to reconcile. |

## Allowed audit fee rubrics

| Legal basis | FeeRubric | SAP material number |
|---|---|---|
| EMKG | REGISTRATION_RENEWAL_MELTERS_LICENCE | 531000672 |
| EMKG | PROFESSIONAL_LICENSE_TRADER | 531000677 |
| EMKG | PURCHASE_MELTING_GOODS | 531003332 |
| EMKG | HALLMARKING | 531000409 |
| GWG | BANK_TRADE_FEES | 531003330 |
| AGREEMENT | HALLMARKING | 531000409 |

The five enum values already exist in the inspected billing checkout. These
are allowed choices, not creation-time defaults or an automatic mapping from
the business partner's licence. The AGREEMENT singleton is the user's explicit
clarification of AK6.8's grouping.

## Existing #7b documentation action: URLs now supplied

Current AK5.6 supplies these form URLs. They are no longer missing source
evidence; use them when completing the existing input-form configuration
action. #7b is carried forward verbatim in this B20-only FA delta, without an
unrequested wording/configuration rewrite.

| Language | Supplied URL |
|---|---|
| DE | https://www.bazg.admin.ch/dam/de/sd-web/dcffiqmTa7vC/gesuch_vereinbarungen.docx |
| FR | https://www.bazg.admin.ch/dam/fr/sd-web/dcffiqmTa7vC/demande_contrats.docx |
| IT | https://www.bazg.admin.ch/dam/it/sd-web/dcffiqmTa7vC/domanda_contratto.docx |
| EN | https://www.bazg.admin.ch/dam/de/sd-web/2yIfdR9iEa-K/application_contracts.docx |

## Unchanged and deferred artifacts

No Kafka contract, audit-created field, new API integration, PAMS role or
application fee is added by B20. Existing v3 event/consumer rollout and
cancellation, milestone and navigation documentation remain unchanged.

V4 contains the updated architecture description HTML and documents only.
No new draw.io source, diagram-export HTML or PNG is generated or copied.
The existing attachment macro and metadata remain verbatim. Diagram/preview
validation is explicitly deferred: the retained source still depicts the
old lookup/#10 and v3's PNG remains empty. Approved does not mean a fully
diagram-synchronized Ready bundle or Confluence publication.
