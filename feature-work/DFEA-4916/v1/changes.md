# DFEA-4916 - Changes in v1

Initial version: draft invoices for agreement applications and manual agreement audits (BillableKind AUDIT), edit/release via billing-ui 3-dot menu (D6), audit invoice banners/deeplinks, new audit events, invoice event versions, NE upload as payment

## Affected AKs, decisions and architecture sections

Baseline: initial assessment (no previous version). Sources: DFEA-4916 page
rev 35, DFEA-4758 page rev 393 (captured 2026-11-27); user answers of
2026-11-27, 2026-11-30 and 2026-12-02 in `sources/additional-context.md`.

| # | Component | Scope in v1 | AKs | Decisions |
|---|---|---|---|---|
| 1 | prezius-application-service | New consumer of `PreziusInvoiceCreatedEvent`, `invoiceSentAt`; new invoice event versions without logic change | AK6.4-AK6.7, AK6.14 | D5, B12 |
| 2 | prezius-application-ui | Invoice deeplink visibility (EMK from accepted, business partner from INVOICE SENT) | AK6.6 | B13 |
| 3 | prezius-billing-service | DRAFT status, `BillableKind.AUDIT` / `AuditBilling`, draft creation for agreement applications, edit/release/delete drafts, manual audit invoices, cancellation, NE upload as payment, search | AK6.0-AK6.4, AK6.7, AK6.8, AK6.11-AK6.14, AK5.9 | D1, D3, D4, D6, B9, B10, B15-B17 |
| 4 | prezius-billing-ui | DRAFT/AUDIT filters, reference ID, 3-dot menu "Rechnung bearbeiten" (ALVA-286 dialog) and "Rechnung freigeben" | AK6.2, AK6.3, AK6.11, AK6.12 | D6, B5 |
| 5 | prezius-audit-service | Invoice timestamps, agreement eligibility and `controlOffice` on manual audit creation, new events, close without report, first submission without upload for application audits, invoice consumers, banners | AK5.2, AK5.3, AK5.6, AK5.7, AK5.9, AK6.8, AK6.9 | D1, D3, D5, B3, B14 |
| 6 | prezius-audit-ui | "Audit anlegen" for agreements (flagged), invoice banners, invoice deeplink | AK5.2, AK5.3, AK5.8 | B4 |
| 7a | prezius-input-service | New `PreziusInvoiceCreatedEvent` version | AK6.14 | - |
| 7b | prezius-input-ui | Agreement audit form link; URLs pending from EMK | AK5.6 | B3 |
| 8 | Kafka events | New audit events, `BillableKind.AUDIT` (BACKWARD), `PreziusInvoiceCreatedEvent` with `billableReferences` (FORWARD) | AK5.9, AK6.3, AK6.8 | D1, D3 |
| 9 | Release | Reuse `DFEA_4758_AGREEMENTS` on audit-ui; ungated parts and deployment order | - | B11 |
| Diagram | - | First diagram: audit-, billing-, application- and input-scs; new audit events (blue), new invoice event versions (orange), existing application/audit cancel events (grey); flag ribbon on audit-ui | - | - |

AK4.0, AK4.1.A, AK4.7 and AK4.10 are covered by DFEA-4758 (B1, B2): no rows.
The manual action "Entwurf löschen" was dropped (2026-12-02).

## Draw.io macro

First publication: attachment `dfea-4916-architecture`, `revision` 1 (intended
first upload; adjust to the actual attachment revision after upload),
`diagramWidth` 2041, `height` 1261 from the rendered model bounds. The page
currently embeds an outdated copy of the DFEA-4758 architecture cell
(attachment `dfea-4758-architecture`); replace the whole architecture-cell
content.

## Compatibility and release

- #8 B: consumers (application-scs, audit-scs, input-scs) before billing publishes AUDIT invoices.
- #8 C: billing publishes the new `PreziusInvoiceCreatedEvent` version before the new consumers.
- Prerequisites: DFEA-4758 #7a office from `controlOffice`; ALVA-286 merged (D6).

## Open / deferred

- No open architecture questions.
- AK5.6 form URLs (EMK) and AK6.3 page wording (INVOICE REFUNDED -> INVOICE CANCELLED) are non-blocking.

## Correction 2026-12-07 (output-only, same version)

Requested by the user: name the use cases and endpoints of #3 C. Approved
inputs, decisions and diagram unchanged.

| # | Section | Change |
|---|---|---|
| 3 | C | Rewritten as three use cases: new `UpdateDraftInvoiceCostsUseCase` (`PUT /ui-api/invoices/{invoiceId}/draft-costs`), new `ReleaseDraftInvoiceUseCase` (`POST /ui-api/invoices/{invoiceId}/release-transition`), reused `DeleteInvoiceItemUseCase` extended by a DRAFT rule (no endpoint) |
| 3 | D, E | Draft deletion references `DeleteInvoiceItemUseCase` (C) |
| 3 | B, G, Dependencies | DFEA-4758 #7a (office from `controlOffice`) now stated as defined there (T1 done) |
| - | documentation-updates.md | #3 C rows updated; "Delete Order Invoice Item" page added |

Republish: replace the architecture cell again with the corrected HTML; the
diagram attachment is unchanged.

## Correction 2026-12-07 (2) (output-only, same version)

Requested by the user: the update use case takes positions instead of a
single cost, so it can be extended to other billing types without an API
change. Decisions unchanged.

| # | Section | Change |
|---|---|---|
| 3 | C | `UpdateDraftInvoiceCostsUseCase` (`PUT .../draft-costs`) renamed to `UpdateDraftInvoicePositionsUseCase` (`PUT /ui-api/invoices/{invoiceId}/draft-positions`); input `invoiceVersion` + `updatedPositions` [`positionId`, `costNoVat`] like the ALVA-286 correction; APPLICATION/AUDIT expose and accept exactly one position with `positionId` = billing id (no matching by fee rubric) |
| - | documentation-updates.md | #3 C row updated |

Republish: replace the architecture cell again; diagram unchanged.
