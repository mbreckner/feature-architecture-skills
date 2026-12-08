# DFEA-4916 - Architecture versions

<!-- feature-work:versions:start -->
| Version | Created | Input snapshot | Changes | Approval | Status |
|---|---|---|---|---|---|
| [v1](v1/) | 2026-12-02T17:00:25+01:00 | [8fe09914517e](v1/sources/manifest.json) | Initial version: draft invoices for agreement applications and manual agreement audits (BillableKind AUDIT), edit/release via billing-ui 3-dot menu (D6), audit invoice banners/deeplinks, new audit events, invoice event versions, NE upload as payment<br/>In-place correction 1: User request 2026-12-07: "in #3C we have three different use cases, can you rewrite this point by also naming the usecase and endpoint? ... Update this in v1 directly and show me here how it looks". Output-only: name use cases/endpoints in #3 C; sync prerequisite wording after T1 (DFEA-4758 #7a) was reported done.<br/>In-place correction 2: User request 2026-12-07 (question form: matching=billingId, apply=true): #3 C update use case takes positions instead of a single cost - UpdateDraftInvoicePositionsUseCase, PUT /ui-api/invoices/{invoiceId}/draft-positions, input invoiceVersion + updatedPositions [{positionId, costNoVat}], positionId = billing id, APPLICATION/AUDIT exactly one matching position. Output-only; decisions unchanged.<br/>In-place correction 3: User 2026-12-08 requested synchronization from the manually updated Confluence FA table, with Confluence the master and no additional edits. Confirmed question form: sync_scope=v1, open_question=preserve. Mirror publication revision 86 in v1, align documentation-updates.md and record sync/validation history; keep original approved input snapshots, decisions and local diagram/PNG unchanged. Preserve open questions verbatim, without resolving them. | User approved the initial assessment and requested v1 on 2026-12-02 (question form: "Approve the assessment and create v1" = true). Decisions D1, D3, D4, D5, D6 agreed; D2 superseded; B1-B17 resolved; rows #1-#9 approved 2026-11-27, #3 C/#4 B/#5 E/#7b re-approved 2026-12-02. | Ready |
<!-- feature-work:versions:end -->

## Notes

Local versions are independent of Confluence attachment revisions.
