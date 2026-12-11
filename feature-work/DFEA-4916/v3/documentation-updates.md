# DFEA-4916 - Manual documentation updates for v3

This is the v3 delta against the registered edited-v2 baseline. Unaffected
[v2 documentation actions](../v2/documentation-updates.md) remain applicable.
The rows below supersede its lookup-specific guidance; do not implement the
withdrawn #3H API or #10B client grant. These are manual tasks, not published
changes or application implementation.

| Architecture ID/section | Confluence page | Part to update | Required change |
|---|---|---|---|
| #1C | [Application use cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1107593812) | CancelApplicationUseCase: expiry branch and event output | After invoice expiry causes the existing system transition to CANCELLED, publish the existing application-canceled event too. Remove only expiry-specific publication suppression; preserve the already-CANCELLED system guard, previous-status/accepted reference and transactional publication. Update the cancellation flow and the expired=true test expectation. The parent page is the known reference; no child-page URL is invented. |
| #3E | [Cancel one invoice](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089) | Automatic cancellation request: already-CANCELED invoice | If Billing receives an automatic cancellation request and the related invoice is already CANCELED, log the request and finish successfully. Do not change or save the invoice, or create or publish another correction. Keep cancellation by invoice ID in the UI unchanged; repeating it there still returns an error. |
| Removed #3H | [Billing use cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/786624546) | Proposed audit source-reference public lookup | Withdraw the new lookup use case/API/client from this feature. Existing public invoice reads and internal source-reference queries remain unchanged; do not replace them or add a new public audit API. |
| #5A | [Audit domain model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582841936) | AuditCase fields and invoice relationship | Add nullable invoiceReleasedAt/invoicePaidAt using the service's agreed timestamp conventions and a new nullable-column migration, without fabricated historical defaults. No invoice ID/existence flag/current invoice-status projection is required. Explain optimistic DRAFT, accepted legacy/billing-disabled behavior, and payment not changing audit status. |
| #5F | [Audit use cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582850778), [Audit domain model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582841936) | New milestone-update use cases and event inputs | Define idempotent created/paid milestone updates. AUDIT references match auditCaseId; APPLICATION references match applicationId. Finalize the release-event time mapping, preserve paid precedence, and specify reliable correlation/retry/replay when an event precedes the relevant audit. Unrelated application references do not create audits. Add no draft-created, expired or canceled invoice reader in audit. |
| #5G, unchanged #6B labels | [Resolve Audit Infobanner](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1616382743) | Employee actor filter and banner table | Across legal bases, CANCELED audit suppresses invoice banners; otherwise paidAt milestone wins, then releasedAt, otherwise optimistic DRAFT. Retain all existing audit banners, including CLOSED/CANCELED, and unchanged BP behavior. Manual invoice expiry keeps the last milestone banner; it is not current billing status. Keep the existing UI label text. |
| #6C | [DFEA-4916](https://confluence.bit.admin.ch/spaces/EMK/pages/1836665196) | AK5.8 / audit-details invoice deeplink | Employee link across legal bases/origins: APPLICATION/applicationId or AUDIT/auditCaseId. Show without an existence lookup, including canceled audits, manual invoice expiry and possibly empty delayed/older/billing-disabled cases. Standalone BillableKind.MANUAL invoices remain unrelated. |
| #8B, unchanged #8C | [DFEA-4916](https://confluence.bit.admin.ch/spaces/EMK/pages/1836665196) | Event consumer inventory and detailed contract preparation | Audit consumes the new created and paid versions, not expired/document-uploaded invoice events. #8C already names audit's created reader and stays verbatim in the FA. Finalize timestamps, schemas/defaults and compatibility without inventing registered versions. Existing audit-created/deleted event envelopes and billing-created reader adaptations are unchanged. |
| #1C/#3E/#9B | [Application use cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1107593812), [Cancel one invoice](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089) | Cross-service cancellation and deployment order | Billing expiry cancels the invoice and emits expired; application cancels and emits application-canceled; Billing handles the already-canceled invoice successfully without another correction; audit cancels, and existing terminal guards stop feedback. Deploy this Billing behavior before the additional application publication trigger. Test one financial cancellation/correction and a bounded event chain. |
| #9A/#9B, removed #10B | [DFEA-4758](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809), [DFEA-4916](https://confluence.bit.admin.ch/spaces/EMK/pages/1836665196) | Release/PAMS scope | Remove only the new audit-to-billing technical lookup grant/deployment dependency. Preserve #10A employee tenant grants and flag interpreters. Milestones/links are not newly gated; unresolved B20 mappings still block financial creation per basis. Keep consumer-first readiness before AUDIT publication, including billing-created at draft creation. |

## Deferred and unchanged work

The user explicitly excluded diagram regeneration. Existing XML/PNG and
attachment metadata are retained, but their lookup depiction is not the v3
design. Update that diagram only when requested; v3 is not marked as a fully
diagram-synchronized Ready bundle.

The fee-rubric question remains with the EMK business/product owner and blocks
the affected activation, not this HTML delta. The existing missing audit-form
URLs remain unchanged. No domain/use-case pages, Confluence content, message
registry or application repositories were modified.
