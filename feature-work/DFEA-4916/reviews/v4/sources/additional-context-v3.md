# DFEA-4916 v3 - Confirmed supplementary context

Source: user architecture discussion and explicit new-version requests on
2026-12-10. This clarifies/overrides v2 D5/B4 and adds D10; unchanged business
requirements and other decisions remain in force.

## Confirmed functional direction

- Accept asynchronous invoice creation: MANUAL audit creation triggers an
  AUDIT draft; APPLICATION audits and billing both react to application
  acceptance. These are target feature flows, not a claim that the inspected
  checkout already implements DRAFT/AUDIT.
- Store invoiceReleasedAt/invoicePaidAt on AuditCase from invoice-created/
  invoice-paid events. Do not add a live billing lookup, invoice ID, existence
  flag or current invoice-status projection solely for the selected display.
- Employees may follow the generic invoice-overview link before an invoice
  exists. Use APPLICATION/applicationId or AUDIT/auditCaseId, across legal
  bases. BillableKind.MANUAL standalone invoices are unrelated.
- The user selected optimistic-for-all, including older/billing-disabled
  audits, after the possible indefinite presumed-DRAFT display was explained.
  Do not fabricate historical timestamps or create retroactive invoices.
- PAID takes precedence over RELEASED. Otherwise both timestamps absent means
  optimistic INVOICE_DRAFT. AuditCase.CANCELED suppresses invoice banners while
  keeping the link. Manual audit invoice expiry keeps the last milestone and
  the link; add no audit invoice-expired reader.
- Keep B20: per-basis unresolved fees disable automatic billing even with
  DFEA_4758_AGREEMENTS on. Display does not change creation policy.
- Publish PreziusApplicationCanceledEvent after expiry-triggered application
  cancellation. Make an already-CANCELED invoice a logged no-op only through
  source-reference/event cancellation, before storing or publishing another
  correction. Preserve invoice-ID/UI rejection and actual errors.
- Keep existing system-already-CANCELLED and audit-already-CANCELED guards.
  Deploy billing's no-op before application enables expiry publication.

## Verified code context

The planning investigation read the local audit, billing and application
checkout baselines recorded in the manifest; these are not remote-master or
production claims. Audit has no invoice timestamp fields/readers yet. Billing's
public API reads by invoice ID, while its internal source-reference lookup
already exists. Application expiry invokes cancellation with expired=true;
the handler deliberately suppresses application-canceled publication and its
test asserts that behavior. Billing's source cancellation does not yet ignore
CANCELED; its invoice-ID test currently expects rejection. Existing audit/
application cancellation subscribers and terminal guards bound the feedback.
Final release-time mapping, event-before-audit delivery and schema/rollout
checks remain technical preparation, not invented API/event contracts.

## Baseline and explicit exceptions

The user selected their edited v2, including removal of duplicate #6C, as the
baseline. They separately authorized a guarded, tested output-adoption option
in the workflow helper and removal of exactly two stray empty opening p tags
before #3E/#6B. All other manual wording, links, envelopes and review markers
are retained. The registered v2 inputs/decisions are not rewritten.

The user explicitly approved executing the saved plan as a new version and
requested exact changed subsection blocks for partial updates. Preserve every
unaffected row/subsection verbatim; do not make wording-only improvements.

The latest request excludes draw.io regeneration. Keep XML/PNG unchanged and
record their semantic update as deferred; do not claim a current v3 drawing.
No application edits, commits, personal-skill deployment, Confluence
publication, registry changes, pulls or branch switches are authorized.
