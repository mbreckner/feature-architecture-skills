# DFEA-4916 - Changes in v2

Approved eleven-point review: authoritative billing lookup for all process-linked audits; all new MANUAL-audit drafts with per-basis fee-rubric activation block; explicit submission guard; tenant-scoped billing permissions and PAMS correction; inline draft APIs with versioned release; invoice-to-application backlink; no redundant AuditBilling classification; backward-compatible ungated invoice links

## Affected AKs, decisions and architecture sections

Baseline: immutable Ready v1, including its 2026-12-08 synchronization from
Confluence publication revision 86. Original feature/prerequisite snapshots
remain at revisions 35/393; four newly linked use cases were captured and read
at revisions 7, 4, 6 and 13. The user's approved selections and explicit
fee-rubric deferral are in this version's source context and decision snapshot.
No application repository, Confluence page or event registry was modified.

| User point | Sections | Change from v1 | Decision / criteria |
|---|---|---|---|
| 1 - audit invoice banners | #3H, #5A/#5F/#5G, #6B | All process-billed audits across legal bases use actual billing availability/status. Remove timestamp-based audit draft inference; absent/deleted/canceled invoices do not become false drafts. Lookup failures remain explicit errors/unavailable. | D5, B4; AK5.3 |
| 2 - first document submission | #5E | Keep the GP action; use existing DOCUMENTS_REQUIRED + lastRequestedAt in the shared domain guard for initial APPLICATION + AGREEMENT in REVIEWING_DOCUMENTS. No automatic date-confirmation submission or new flag. Further requests/manual audits retain upload checks. | D7, B3; AK5.6 |
| 3 - audit invoice link | #3H, #5F, #6C | Remove agreement-only visibility. Match APPLICATION/applicationId or AUDIT/auditCaseId through billing; standalone MANUAL invoice references stay unlinked. | B4 supersedes v1; AK5.8 |
| 4 - manual audit invoices | #3A/#3D, #5B, #8A, #9 | All new MANUAL audits across EMKG/GWG/AGREEMENT are in scope. CHF 0 initially and 30 days remain; legal-basis fee mapping is open and blocks affected activation. Flag automatic creation in billing. Application audits still have only the application invoice. | D1, B18, explicitly deferred B20; extension of AK6.8 |
| 5 - UI permissions | #4B, #10 | Explicit employee billing/update, matched to invoice tenant. Fachadmin write access is BAZG only; read remains BOTH. No new release permission or BP mutation right. | B19; AK6.13 |
| 6 - endpoint permissions | #3C, #10 | Positions uses employee billing/read; PUT/POST require billing/update, loaded invoice-tenant authorization, DRAFT and matching invoiceVersion. Technical audit lookup has a separate read-only service-client grant. | B19; AK6.2/AK6.13 |
| 7 - unexplained references | Published column throughout | Replace bare decision references such as D6 with the actual correction-dialog reuse/dependency in words. Stable decision IDs remain in the local log, not as unexplained feature-page requirements. | D6 retained |
| 8 - OpenAPI | #3C and code macro | Add only defined new path fragments; short inline request objects, no one-use request components. Both edit and release require invoiceVersion; stale release cannot silently use changed costs. Reuse the existing positions response. | Approved inline-version-both; AK6.2 |
| 9 - application backlink | #2, #4C | Add invoice-to-application navigation in billing-ui using existing APPLICATION/billableId and business reference. Keep document navigation separate; no new application endpoint or persisted back URL. | Reverses B13; AK6.6 |
| 10 - AuditBilling fields | #3A | Do not persist origin or legalBasis. MANUAL is invariant; event basis selects configuration transiently. Persist actual rubric/costs. Remove duplicated legalBasis text and the assumed HALLMARKING default. | D8, B20 |
| 11 - visibility flag | #1A, #2, #9 | No extra visibility flag. Preserve old immediate/historical application links; use release timestamps only for draft-capable agreement applications. Backend draft exclusion is unconditional. Replace the old assertion that all new behavior is reachable only from agreement entry points. | D9; AK6.6 |

## Added, replaced and retained component scope

- **Replaced:** the audit-side invoice timestamp projection and proposed
  invoice-created/paid consumers are replaced by an authenticated synchronous
  public billing lookup. Application release/payment tracking stays.
- **Added:** public source-reference lookup capability and OAuth2 read client;
  detailed lookup use case, route and response must be defined before
  implementation. No invented URI is presented as an agreed contract.
- **Added #10:** explicit PAMS tenant grants and technical read-client
  authorization. This reverses DFEA-4758 #14's planned unscoped Fachadmin write
  grant, not unrelated permissions.
- **Retained:** single-cost editing, correction-dialog reuse, no manual draft
  deletion, existing cancellation/ZKP5 policy, all-NE upload/payment behavior,
  agreement report exception and form URL dependency.
- **Not added:** automatic invoice relationships for legacy standalone MANUAL
  invoices, retroactive billing, a second application-audit invoice, invoice
  detail pages, audit cost-summary PDFs, or a new microservice.

## Required dependent contract completion

The captured create-audit-invoice use case already publishes
`PreziusBillingCreatedEvent` at draft creation. The code check found that its
builder serializes a typed BillingType. AuditBilling therefore requires
`BillingType.AUDIT` in the domain and that existing event contract, not only
BillableKind.AUDIT in invoice events.

This mandatory caller adaptation is made explicit in #7aB/#8D and new **#11
prezius-document-service**:

- Input updates its reader but retains the MANUAL-only additional-document
  branch; AUDIT must not create that invoice context while still DRAFT.
- Document-service currently converts the event enum by name and handles
  non-order kinds by skipping cost-summary generation. It must recognize
  AUDIT and apply that same explicit skip policy, rather than throw on the
  new kind or generate a new document.
- Both readers update before the first AUDIT billing-created publication.
  Waiting until invoice release would be too late.

This completes the already approved/new-AuditBilling lifecycle, not another
business feature or architecture alternative. Post-approval code-check
baselines are recorded separately in `code-verification.json`; approved
source/assessment/decision fingerprints are not rewritten.

The new created-event reference also includes auditCaseBusinessId because
the captured invoice-creation input already requires it and the overview
must display the audit's business reference. The v1 omission is corrected.
Copied application protocol names/missing record keywords in v1's sketches
are replaced by labeled Avro IDL reference/payload type excerpts. Registry
owners still supply the unchanged standard envelope and validate the final
registered contracts; no full schema implementation is claimed.

## Diagram changes

Existing component IDs and lifecycle colors are preserved.

- Replace invoice-event-to-audit arrows with a new blue synchronous lookup
  arrow and provider-side billing API circle.
- Add the billing-to-application UI backlink.
- Add the billing-service feature-flag ribbon, alongside the retained
  agreement-entry audit-ui ribbon, both with release ID #9.
- Add PAMS #10 outside the Prezius application boundary.
- Show the changed billing-created contract and dependent document-service
  #11, without inventing persistence or a UI for the reactor.
- Keep every other changed invoice event and both new audit events visible.

## Compatibility, activation and remaining preparation

- **Fee rubric remains open:** EMK business/product owner decides the mapping
  per legalBasis. Each unresolved basis is explicitly disabled, even with
  DFEA_4758_AGREEMENTS on. No fallback to HALLMARKING or application pricing.
  An enabled but invalid mapping is a configuration error. The user explicitly
  accepted this activation block in v2.
- **Privacy and rollback:** draft exclusion, reads, release and cleanup remain
  active independently of creation flags. Existing drafts must remain
  manageable after creation is disabled.
- **Historical links:** existing immediate application visibility remains;
  there is no global new-timestamp requirement or artificial backfill.
- **Contracts:** keep the invoice-created producer-first field-addition
  stage; complete invoice and billing-created enum-consumer updates before
  AUDIT activation. Exact next versions are assigned during implementation.
- **Authorization:** Fachadmin read BOTH/update BAZG; expert BAZG; NE admin NE.
  Apply the PAMS correction and the authenticated audit read-client grant
  before their corresponding capabilities are enabled.
- **Dependencies:** DFEA-4758 planned foundation, ALVA-286 dialog/positions
  query, detailed billing-lookup preparation, and EMK audit-form URLs.
- **Manual documentation:** see `documentation-updates.md`, including the
  positions-list input, shared submit guard, source event business ID,
  billing-created consumers, PAMS override and activation configuration.

## Publication boundary

The HTML retains the actually published draw.io macro name
`dfea-4758-architecture` and attachment revision **2** from v1's synchronized
Confluence cell. A local v2 is **not** an uploaded attachment revision.

Attach the new editable diagram and PNG using the intended attachment
workflow, set the macro to the actual uploaded attachment revision, and
replace **only the architecture cell** with this HTML. Macro dimensions must
match this version's locally rendered model bounds. Nothing was published by
this task and no attachment revision was fabricated.

The measured bounds are 2321.5 x 1261; the macro width is rounded up to 2322.
The PNG includes 20 pixels of padding on each side.

## Additional verification

- Repository-required `python3 scripts/run_tests.py`: all 31 tests passed.
- The actual embedded OpenAPI fragment was parsed and its inline schemas
  checked: eight valid/invalid request cases passed, including missing
  versions/positions, negative cost/version and client-supplied tenant
  rejection at the schema level. Stale-version equality remains a server
  guard, not a JSON-schema comparison.
- The seven new/version-changed events, removed audit invoice subscriptions,
  billing lookup, correct flag interpreters and external PAMS placement were
  checked against the diagram.
- The approved input fingerprints and complete Ready-v1 snapshot were
  verified unchanged. No configured Confluence/Jira PAT values were found
  in the feature artifacts.

## HTML-preservation correction 2026-12-09 (same version)

Explicitly authorized by the user: correct v2 in place, restore unchanged
v1 text, retain the agreed functional v2 changes, and make no commits or
personal-skill deployment. Approved sources, assessment and decisions stay
unchanged; this is an output-only correction.

| Treatment | FA sections | What changed in this correction |
|---|---|---|
| Verbatim v1 restoration | #1B/#1C, #3B/#3F/#3G, #4A, #5B/#5C/#5D, #6B, #7aA | Restore original headings, wording, links, markup, data-UUIDs and ordering. No grammar/style cleanup. |
| Entire row preserved from v1 | #7b | Copy the complete original row, including Component/FF/Description, without rewriting it. |
| Approved reference-only exception | #3E | Restore the v1 section and change only the stale deletion reference from #3C to #3A. |
| Existing functional v2 text retained | #1A, #2A, #3A/#3C/#3D/#3H, #4B/#4C, #5A/#5E/#5F/#5G, #6A/#6C, #7aB, #8A-D, #9A-B, #10A-B, #11A | Keep these already approved v2 blocks byte-for-byte; do not regenerate or restyle them again. |
| Approved technical clarification | Open technical architecture points | Explicitly list the billing-lookup contract, audit/UI integration and event-contract/rollout verification. Remove only the misleading claim that no architecture alternatives remain. Do not resolve these points or change the agreed design. |
| Unaffected artifacts retained | Draw.io, PNG, rendering.json, documentation-updates.md and all approved input snapshots | Keep them byte-for-byte. Recheck the existing real-render source hash and view the unchanged PNG instead of regenerating an unaffected diagram. |

The restored #5B creation description remains accurate: new event reference
fields are specified in #8A rather than duplicated through rewritten creation
text. #6B retains the original banner labels; changed invoice lookup/state
resolution remains in #5F/#5G. No functional v2 decision is reverted.

Exact raw-HTML checks verified 11 unchanged lettered sections, the complete
#7b row, and #3E with only its authorized reference change. All 24 other
lettered v2 sections and all existing structured macros remain byte-identical
to the previously Ready v2.

Workspace skill sources now require the same incremental approach:
map actual changes to the smallest #/lettered scope, copy unaffected content
verbatim, ask before any necessary nonfunctional exception, and verify the
preserved raw blocks. Style guidance is not permission to rewrite an unchanged
FA. The user will deploy those source updates manually with the copy script;
this task does not deploy or commit them.

Correction validation: all 31 workspace tests and the HTML, draw.io and marker
checks passed without findings. XML, PNG and rendering.json equal their
previously committed v2 bytes; the existing real-render source hash and macro
dimensions match. The unchanged PNG was viewed again. No new rendering,
deployment, staging or commit was performed.

## Edited-baseline registration 2026-12-10 (same version)

The user explicitly selected the currently edited v2 HTML, including removal
of the duplicate #6C, as the authoritative baseline for v3. Its directory
fingerprint no longer matched the previous Ready record. The authorized
guarded adoption records both hashes in correction history, preserves approved
inputs, and does not restore or rewrite the architect's edits.

The only separately authorized HTML repairs remove the two unmatched empty
opening `<p>` tags immediately before #3E and #6B. All wording, headings,
links, examples, event envelopes and review markers remain exact. XML, PNG,
rendering evidence and macro metadata remain unchanged. The existing PNG was
viewed again; no rendering, publication, deployment or commit was performed.

The helper's adoption safeguards passed the 64-test workspace suite. Normal
artifact checks still precede Ready; the prior recorded Ready fingerprint is
retained rather than replaced in history without an adoption record.
