# DFEA-4916 - Architecture versions

<!-- feature-work:versions:start -->
| Version | Created | Input snapshot | Changes | Approval | Status |
|---|---|---|---|---|---|
| [v1](v1/) | 2026-12-02T17:00:25+01:00 | [8fe09914517e](v1/sources/manifest.json) | Initial version: draft invoices for agreement applications and manual agreement audits (BillableKind AUDIT), edit/release via billing-ui 3-dot menu (D6), audit invoice banners/deeplinks, new audit events, invoice event versions, NE upload as payment<br/>In-place correction 1: User request 2026-12-07: "in #3C we have three different use cases, can you rewrite this point by also naming the usecase and endpoint? ... Update this in v1 directly and show me here how it looks". Output-only: name use cases/endpoints in #3 C; sync prerequisite wording after T1 (DFEA-4758 #7a) was reported done.<br/>In-place correction 2: User request 2026-12-07 (question form: matching=billingId, apply=true): #3 C update use case takes positions instead of a single cost - UpdateDraftInvoicePositionsUseCase, PUT /ui-api/invoices/{invoiceId}/draft-positions, input invoiceVersion + updatedPositions [{positionId, costNoVat}], positionId = billing id, APPLICATION/AUDIT exactly one matching position. Output-only; decisions unchanged.<br/>In-place correction 3: User 2026-12-08 requested synchronization from the manually updated Confluence FA table, with Confluence the master and no additional edits. Confirmed question form: sync_scope=v1, open_question=preserve. Mirror publication revision 86 in v1, align documentation-updates.md and record sync/validation history; keep original approved input snapshots, decisions and local diagram/PNG unchanged. Preserve open questions verbatim, without resolving them. | User approved the initial assessment and requested v1 on 2026-12-02 (question form: "Approve the assessment and create v1" = true). Decisions D1, D3, D4, D5, D6 agreed; D2 superseded; B1-B17 resolved; rows #1-#9 approved 2026-11-27, #3 C/#4 B/#5 E/#7b re-approved 2026-12-02. | Ready |
| [v2](v2/) | 2026-12-08T17:35:28+01:00 | [dac488ab13a6](v2/sources/manifest.json) | Approved eleven-point review: authoritative billing lookup for all process-linked audits; all new MANUAL-audit drafts with per-basis fee-rubric activation block; explicit submission guard; tenant-scoped billing permissions and PAMS correction; inline draft APIs with versioned release; invoice-to-application backlink; no redundant AuditBilling classification; backward-compatible ungated invoice links<br/>In-place correction 1: User 2026-12-09 explicitly selected version_mode=correct-v2: correct HTML wording in v2 in place, no new version or functional decisions. Restore unchanged v1 sections verbatim and preserve the current XML/PNG with matching real-render evidence. Approved only the stale #3E deletion reference correction and explicitly listing the three technical open points. Update skill sources in prezius-feature-work-mb only; no deployment and no commits, user will copy manually.<br/>In-place correction 2: User explicitly authorized registering the current edited v2 HTML as the authoritative v3 baseline, including their removal of the duplicate #6C. User separately approved removing only the two stray empty opening p tags before #3E and #6B and a guarded baseline-adoption helper with tests. Preserve every wording, link, heading and review marker; keep approved inputs and existing XML/PNG unchanged. No commits, deployment or application implementation. | User explicitly approved v2 on 2026-12-08 (approve_v2=true): D5 billing-lookup for audits; D7 existing-state submission guard; D8 no persisted origin/legalBasis; D9 compatible ungated application links; all new MANUAL audits with fee rubric open (B18/B20); reuse billing roles with Fachadmin update BAZG only (B19); self-contained published wording; inline OpenAPI with invoiceVersion on update/release; application backlink. Second confirmation: per-basis-activation-block, owner EMK business/product owner, confirm_v2_with_deferral=true; rubric remains an open business question and unresolved mappings block affected automatic billing. User resumed the interrupted approved task on 2026-12-08. | Ready |
| [v3](v3/) | 2026-12-10T12:46:19+01:00 | [c8d17a224ea5](v3/sources/manifest.json) | D5/B4: replace audit billing lookup with nullable event-based invoice milestones and optimistic employee links; D10: publish application cancellation on invoice expiry with event-only idempotent billing feedback. Remove #3H/#10B; change only #1C/#3E/#5A/F/G/#6C/#8B/#9A/B and dependent metadata/references. All 26 unaffected lettered sections remain verbatim. Existing draw.io/PNG retained; semantic diagram update deferred by user request. | User explicitly requested executing the saved plan and creating a new v3 on 2026-12-10, preserving all functionally unchanged subsections verbatim and showing exact partial-update blocks. D5 optimistic created/paid milestones and generic links, B4 all legal bases/origins with accepted empty/historical links, and D10 expiry cancellation publication with event-path-only billing no-op were explicitly selected. B20 remains deferred with its per-basis activation block. User separately authorized edited-v2 baseline adoption and the two-tag-only XHTML repair; that baseline is now registered. Latest request: create v3, no need to regenerate draw.io; XML/PNG update is deferred and no fully synchronized Ready bundle is claimed. No application edits, commits, deployment or publication. | Approved (diagram deferred) |
| [v4](v4/) | 2026-12-16T13:48:36+01:00 | [f211b2a25fb7](v4/sources/manifest.json) | B20 resolved: MA selects the audit fee rubric in the existing cost dialog before release; retain legalBasis in AuditBilling (D8), EMKG four choices, GWG BANK_TRADE_FEES only, AGREEMENT HALLMARKING only. Change #3A/#3C/#3D/#4B/#5A/#9A and dependent OpenAPI/configuration/business text; preserve all other v3 sections verbatim. HTML and documents only; no new draw.io or PNG, with diagram validation explicitly deferred.<br/>In-place correction 1: User 2026-12-16 explicitly requests correction of the current v4 outputs: mirror the previously shown #3A/#9A removals of legacy-AUDIT reconciliation wording in changed-sections.md and v4/documentation-updates.md, and remove the entire Open technical architecture points, Resolved business clarification and documentation, and Acceptance-criteria mapping sections from the architecture HTML and mirrored blocks. User confirmed there will be no existing AUDIT invoices. Preserve all other HTML, normal release validation, APPLICATION compatibility, approved assessment/sources/decisions, previous versions, and all diagrams/PNG. This is a same-v4 output-only correction, not a new numbered version; retain the explicit Approved-with-diagram-deferred status after validation. | User on 2026-12-16 explicitly requested creation of v4 after the B20 section-impact discussion. The confirmation selected v4_outputs=html-and-documents (no new draw.io/PNG), audit_context=persist-legal-basis and agreement_options=hallmarking-only, plus approved-diagram-deferred for v3. The approved scope resolves B20: employee fee selection in the existing cost-edit dialog before release; EMKG four AK6.8 rubrics, GWG BANK_TRADE_FEES only, AGREEMENT HALLMARKING only. Update D6/D8 and only #3A/#3C/#3D/#4B/#5A/#9A with dependent OpenAPI/configuration/business text; preserve all unaffected v3 markup. Sources include cached current revision 141 and inherited linked evidence with explicit partial/deferred limitations. No diagram generation, application implementation, publication, registry change or personal-skill deployment. | Approved (diagram deferred) |
<!-- feature-work:versions:end -->

## Notes

Local versions are independent of Confluence attachment revisions.

**Approved (diagram deferred)** records human approval of the architecture and
validated HTML, not a fully diagram-synchronized Ready bundle or publication.
V3 was explicitly approved in this form on 2026-12-16; its HTML, draw.io source
and existing PNG remain unchanged.

## V4 partial-update index

B20 is resolved: MA selects the audit rubric in the existing cost dialog before
release; Billing retains legalBasis (D8). EMKG has four options, GWG has
BANK_TRADE_FEES only, and AGREEMENT has HALLMARKING only.

Changed FA points: **#3, #3A, #3C, #3D, #4, #4B, #5, #5A, #9, #9A**.
The four parent rows change through their six children; component/FF metadata
stays unchanged. #5A is the dependent activation-reference wording only.

Verbatim FA points: **#1, #1A, #1B, #1C, #2, #2A, #3B, #3E, #3F, #3G,
#4A, #4C, #5B, #5C, #5D, #5E, #5F, #5G, #6, #6A, #6B, #6C,
#7a, #7aA, #7aB, #7b, #7bA, #8, #8A, #8B, #8C, #8D, #9B, #11, #11A**.
No added or removed point.

V4 contains updated architecture description HTML and documents only; no new
draw.io or PNG is generated or copied. The retained diagram limitation stays
explicit. APPLICATION inputs/behavior, Kafka contracts and v3 deployment
dependencies remain unchanged.

The authorized same-v4 output correction removes legacy-AUDIT reconciliation
wording in #3A/#9A and the three standalone technical/business/AK-mapping detail
sections. The copy-ready blocks and documentation mirror these changes;
normal validation, APPLICATION compatibility and diagram deferral are unchanged.

[Detailed changes](v4/changes.md) |
[Exact replacement blocks](v4/changed-sections.md) |
[Manual documentation updates](v4/documentation-updates.md).

## V3 partial-update index

Baseline: the registered edited v2. Changed: **#1A, #1C, #3C, #3E, #4B, #4C, #5A, #5F, #5G,
#6C, #7aB, #8B, #8C, #8D, #9A, #9B, #11A**. Removed: **#3H, #10A, #10B**;
the complete #10 row is omitted. No added lettered section.
Component labels #3/#5 and affected lookup dependencies/open points/AK
references also change. Exact replacement blocks: [v3/changed-sections.md](v3/changed-sections.md).

Verbatim lettered sections: **#1B, #2A, #3A, #3B, #3D, #3F,
#3G, #4A, #5B, #5C, #5D, #5E, #6A, #6B, #7aA,
#7bA, #8A**. Complete rows **#2, #7b** are unchanged.

Post-draft corrections include the agreed automatic/UI cancellation handling
(#3E), concise invoice consumers (#5F), expandable invoice rows and source-detail
links (#4C), and shorter contract-only compatibility wording (#7aB/#8D).
Input's MANUAL-only document-creation logic stays unchanged.
The previous correction replaces read with update only in #3C's two role bullets,
adds matching endpoint-role bullets in #4B, and omits #10A/profile scope.
The previous wording-only correction clarifies #1A as finding the referenced
application and recording its invoice release time, and shortens #11A to an
event-version update and ignoring AUDIT. No other HTML wording changes.
The previous correction further shortens #1A's three bullets only, without
changing its scope or heading.
The previous correction adds #5F's existing error-handling-service retry rule for
an expected audit that does not yet exist and removes the resolved early-event
open point. The pending EMKG/GWG invoicing question is unchanged.
The previous correction specifies the business-time mapping in #5F/#8C:
identity.created for release/direct-REQUESTED creation, payload.paidAt for
payment. The timestamp question and already-validated contract/rollout
question are removed; the business question stays untouched.
The latest correction mirrors the architect's specific CancelApplicationUseCase
link in #1C's second bullet only. Repository skill sources now require direct
use-case/diagram links in the affected bullets rather than generic header
links alone. Other FA content and diagram artifacts stay unchanged.

Diagram regeneration is explicitly deferred. V3 provides the current HTML
and copy-ready delta, with a visible retained-diagram notice; it is not marked
as a fully diagram-synchronized Ready bundle.
The retained drawing's #10 marker now has no table row.
