# DFEA-4916 - Manual documentation updates for v1

| Architecture ID/section | Confluence page | Part to update | Required change |
|---|---|---|---|
| #1 A | [application Domain Model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1069428283/application+Domain+Model) | `Application` fields | Add nullable `invoiceSentAt` (set from `PreziusInvoiceCreatedEvent`, billableKind APPLICATION) |
| #3 A | [billing - Domain Model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/661648333) | `InvoiceStatus`, `BillableKind`, `BillingType`, Billing hierarchy | Add `DRAFT`, `AUDIT`; new subtype `AuditBilling` (`auditCosts`, fee rubric HALLMARKING, initially 0 CHF); costs editable only in DRAFT; `paymentDueOn` set on release |
| #3 A | [Status Transition Diagram (billing)](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1198614792) | Invoice status diagram | Start DRAFT for agreement applications/manual audits; DRAFT -> REQUESTED (release); DRAFT -> deleted (application cancelled, manual audit deleted/cancelled) |
| #3 B | [Create invoice item for application](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/786624554) | Input and flow | Office from `controlOffice` of the event; agreement types create DRAFT without SAP command / `PreziusInvoiceCreatedEvent` |
| #3 C | [billing-scs - Use Cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/786624546) | New use case pages | `UpdateDraftInvoiceCostsUseCase` (`PUT /ui-api/invoices/{invoiceId}/draft-costs`) and `ReleaseDraftInvoiceUseCase` (`POST /ui-api/invoices/{invoiceId}/release-transition`); positions query `GET /ui-api/invoices/{invoiceId}/positions` (ALVA-286) extended to DRAFT APPLICATION/AUDIT invoices |
| #3 C | [Delete Order Invoice Item](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1865368644/Delete+Order+Invoice+Item) | Title, input and flow | Generalise to "Delete Invoice Item": input `billableId` / `billableKind` (ORDER, APPLICATION, AUDIT); DRAFT invoice -> physical delete of item and invoice, no correction/SAP; triggers incl. audit deleted/canceled and application canceled |
| #3 D | billing-scs - Use Cases | New use cases | Create/delete/cancel manual audit invoice from `PreziusAuditCaseCreatedEvent` / `DeletedEvent` / `CanceledEvent` (to be defined) |
| #3 E | [Cancel one invoice](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1245098089) | Flow | DRAFT -> delete instead of cancel |
| #3 F | [Finish Invoicing](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/805235817) | NE invoice upload | Upload of an NE (CDFC) invoice document sets PAID and publishes `PreziusInvoicePaidEvent` |
| #3 F | [Mark invoice as paid](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1241034654) | Triggers | Add NE invoice upload as second payment trigger |
| #3 G | billing-scs - Use Cases - search invoices (`GET /ui-api/invoices`) | Filter inputs | Status DRAFT, billableKind AUDIT; DRAFT never visible to business partners |
| #5 A | [audit Domain Model](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582841936) | `AuditCase` fields | Add nullable `invoiceSentAt`, `invoicePaidAt` |
| #5 B | [Create manual auditCase](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1594107283) | Input and result | Input `controlOffice`; AGREEMENT eligibility by agreement types; publishes `PreziusAuditCaseCreatedEvent` |
| #5 C | [Delete Manual AuditCase](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582850821) | Result | Publishes `PreziusAuditCaseDeletedEvent` |
| #5 D | [4 - Close AuditCase](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1608784186) | Guard | legalBasis AGREEMENT closes without final report |
| #5 E | [DocumentReview-Flow](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1663849200) | Submit guard | Agreement application audits: first submission without upload; check after a further document request |
| #5 F | [audit-scs Use Cases](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582850778) | New consumers | Invoice created/paid -> set `invoiceSentAt` / `invoicePaidAt` |
| #5 G | [Resolve Audit Infobanner](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1616382743) | Banner table | Add INVOICE_DRAFT, INVOICE_SENT, INVOICE_PAID (EMK, legalBasis AGREEMENT, all statuses) |
| #6 | [Determine available audit case actions](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/1582851369) | - | No change expected; check only if the invoice deeplink is modelled as an action |
| #8 | Prezius Kafka messaging / event catalogue | Event list | New `PreziusAuditCaseCreatedEvent`, `PreziusAuditCaseDeletedEvent`; new versions of the four invoice events; new consumers (billing for audit events, application-/audit-scs for invoice created/paid) |
