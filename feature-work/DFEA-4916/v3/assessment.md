# DFEA-4916 - Impact assessment for v3

The user approved the session plan and requested v3. Baseline: their edited v2,
registered through the authorized output-adoption correction with only the two
separately approved empty-tag repairs. V1 and the registered v2 stay unchanged.
No application implementation, publication, deployment or commit is in scope.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| #1 - prezius-application-service | Propagate expiry-triggered application cancellation to the existing downstream processes. | AK6.4, AK6.7 |
| #3 - prezius-billing-service | Avoid a second cancellation when an already canceled invoice is reached through its source; remove the new audit lookup. | AK6.7; AK5.3, AK5.8, AK6.9 |
| #5 - prezius-audit-service | Show employee invoice milestones without a live billing dependency; hide invoice banners on canceled audits. | AK5.3, AK6.9 |
| #6 - prezius-audit-ui | Keep the employee source-reference invoice link, accepting an empty overview during delay or when no invoice exists. | AK5.8 |
| #8/#9 - Contracts and release | Restore the audit milestone readers and deploy safe cancellation handling before the additional trigger. | AK5.3, AK6.4, AK6.7, AK6.9 |
| #10 - PAMS | Remove only the lookup-specific technical client permission. | AK6.13 |

## Architecture decisions

### D5 - Event-based audit invoice milestones

**Decision:** Persist nullable release/payment timestamps from invoice-created
and invoice-paid events. Before either milestone, presume DRAFT; PAID wins if
events arrive out of order. Invoice information is employee-only, across legal
bases. AuditCase.CANCELED suppresses invoice banners, not the link. Manual
invoice expiry keeps the last milestone banner and link. The user accepts
generic links and presumed drafts for older/billing-disabled cases too.

**Alternatives considered:** V2's live lookup; a presence/cancellation projection
with additional state/events.

**Rationale / trade-off:** Accepted asynchronous display avoids another public
billing endpoint/client and read-time failure coupling. It does not prove
invoice existence or reflect every later billing state. Missing historical
events can leave an optimistic draft indefinitely; no fabricated timestamps
or retroactive invoices are introduced. Financial creation/activation stays
subject to the existing flag and B20.

**Status:** Agreed; supersedes the audit part of v2 D5. Reliable early-event
handling and the release timestamp source remain explicit technical preparation.

### D10 - Publish cancellation and make its feedback idempotent

**Decision:** Publish the existing application-canceled event after an
expiry-triggered cancellation. Billing's source-reference/event cancellation
treats CANCELED as a logged no-op before persistence/correction. Keep the
interactive invoice-ID rejection and existing terminal application/audit
guards. Deploy billing's guard first.

**Alternatives considered:** Continue suppressing the event and add a direct
audit expiry reader; make every cancellation entry point idempotent.

**Rationale / trade-off:** Existing subscribers receive the actual domain
transition while already completed financial cancellation produces no second
correction. Different event identities still require a state guard.

**Status:** Agreed, including event-path-only scope.

## Business questions

B20 remains explicitly deferred to the EMK business/product owner: an unresolved
per-legal-basis fee rubric blocks automatic billing for that basis, even with
the feature flag on. No other business question is reopened.

## Exact HTML change allowlist

Change only #1C, #3E, #5A/#5F/#5G, #6C, #8B and #9A/#9B.
Remove #3H and #10B without reusing their identifiers. Remove obsolete lookup
scope from the #3/#5/#10 component labels and update only affected lookup
dependencies, technical open points and AK references.

Preserve complete rows #2, #4, #7a, #7b and #11 verbatim. Within changed rows,
preserve #1A/#1B, #3A/#3B/#3C/#3D/#3F/#3G, #5B/#5C/#5D/#5E, #6A/#6B,
#8A/#8C/#8D and #10A verbatim. Preserve unchanged paragraphs, all review
markers, event/OpenAPI macros and actual attachment metadata. In particular
#8C already names audit's invoice-created reader and needs no rewording.

## Artifact scope

The user explicitly requested no draw.io regeneration. Preserve the existing
XML/PNG and identify their lookup depiction as deferred, not as the v3 design.
The HTML and copy-ready changed sections are the current deliverable. Do not
claim a fully diagram-synchronized Ready bundle while that update is deferred.
Sources are reused local snapshots; no claim is made about newer live pages.
