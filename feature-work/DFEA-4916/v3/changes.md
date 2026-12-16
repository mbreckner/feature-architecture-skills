# DFEA-4916 - Changes in v3

D5/B4: replace audit billing lookup with nullable event-based invoice milestones and optimistic employee links; D10: publish application cancellation on invoice expiry and handle already-CANCELED invoices successfully for both automatic and UI/invoice-ID requests. Also specify expandable APPLICATION/AUDIT invoice rows with source-detail links, clarify billing-created compatibility without changing input's MANUAL-only logic, and state billing/update for draft mutations. Remove #3H and the complete #10 row; change only #1A/C/#3C/E/#4B/C/#5A/F/G/#6C/#7aB/#8B/C/D/#9A/B/#11A and dependent metadata/references. All 17 unaffected lettered sections remain verbatim. Diagram updates remain deferred by user request.

Baseline: the user's edited v2, registered after explicit adoption and the
separately approved two-tag XHTML repair. Those baseline repairs are not
functional v3 changes. V1 and the registered v2 remain unchanged.

## Exact partial-update index

Use [changed-sections.md](changed-sections.md) for the exact replacement HTML,
component-cell edits and affected detail/mapping blocks. Delete #3H and the
complete #10 row; keep the remaining identifiers stable.

| FA point | Status | Before -> after |
|---|---|---|
| #1A | Authorized wording clarification | State the concrete work: find each referenced application by billableId and store invoiceReleasedAt from the event. This records release; it does not create or request an invoice. |
| #1C | Changed | Expiry suppresses application-canceled publication -> publish the real cancellation and retain terminal guards. Mirror the architect's direct CancelApplicationUseCase page link in its changed bullet. |
| #3C | Authorized correction | Replace billing/read by billing/update in the two mutation authorization bullets only; all other wording and markup stay exact. |
| #3E | Changed | If an automatic or UI/invoice-ID cancellation request finds the invoice already CANCELED, finish successfully without changing it or issuing another correction; genuine errors remain errors. |
| #3H | Removed | Withdraw the new audit source-reference public billing lookup. |
| #4B | Authorization clarification | Add a billing/update role bullet under each mutation endpoint, using the same format as #3C; retain existing surrounding text. |
| #4C | Changed | Application backlink only -> expand APPLICATION/AUDIT invoice rows and link the expanded business reference to the corresponding application/audit detail view. |
| #5A | Changed | No audit invoice fields -> nullable release/payment milestones with accepted optimistic and historical behavior. |
| #5F | Changed | Synchronous billing lookup -> created/paid event readers with idempotent matching. If the expected audit does not yet exist, throw an exception and use the existing error-handling-service retry. |
| #5G | Changed | Actual matched invoice status -> timestamp precedence, optimistic DRAFT, and invoice-banner suppression when AuditCase is CANCELED. Manual expiry retains the milestone. |
| #6C | Changed | Agreement-only manual baseline wording -> employee source-reference links across legal bases/origins, without existence confirmation; empty/canceled/expired cases keep their links. |
| #7aB | Authorized wording clarification | Clarify event-dependency update only; input's existing MANUAL-only check already ignores AUDIT. No use-case change. |
| #8B | Changed | Audit adds no invoice reader -> add paid reader only, not expired/document-uploaded. #8C already names the created reader. |
| #8C | Timestamp clarification | Reuse identity.created as the release/direct-REQUESTED event time for Application and Audit; preserve it on retry/replay. Existing reference and compatibility bullets stay verbatim. |
| #8D | Authorized wording clarification | Shorten the existing AUDIT enum-extension/reader-update requirement; publication at draft creation and the agreed compatibility approach remain. |
| #9A | Changed | Lookup included in release scope -> remove it; describe ungated optimistic employee milestones/links without changing financial activation. |
| #9B | Changed | Deploy lookup/client before audit reads -> deploy Billing's handling of automatic cancellation requests for already-CANCELED invoices before application expiry publication. |
| #10A | Removed | Omit the profile listing; this feature reuses existing permissions rather than introducing a profile change. |
| #10B | Removed | Withdraw the lookup-specific technical client grant. The complete #10 row is omitted without renumbering other rows. |
| #11A | Authorized wording simplification | Shorten to updating the billing-created event version and ignoring AUDIT messages. No change to document-generation scope. |
| #3/#5 Component cells | Changed metadata | Remove obsolete public-API/billing-client scope labels. |
| Dependencies/open technical points/AK mappings | Required dependent updates | Replace withdrawn lookup preparation/references with milestone timestamp/delivery preparation and cancellation references. |
| Diagram notice | Added disclosure | Explicitly identify the unchanged v2 drawing as deferred context, not the current v3 design. |

No lettered subsection was added. The user later requested that #3E apply the
already-CANCELED handling to both automatic and UI/invoice-ID requests, and
asked to simplify #5F while retaining duplicate-event and business-partner
privacy requirements. Timestamp mapping is now specified in #5F/#8C;
early-event delivery uses the existing error-handling-service retry.
Unrelated sections remain unchanged.

The user also approved the #4C expansion/audit-link addition and concise
#7aB/#8D compatibility wording directly in v3. This does not add input document
creation or audit cost-summary generation.

The previous approval omits #10A, changes only read to update in #3C's two
authorization bullets, and adds matching per-endpoint role bullets in #4B.
The obsolete PAMS deployment sentence and #10 AK references are also removed.

The previous user request clarifies only #1A's first bullet and shortens #11A's
paragraph. No use-case rename, status transition or document behavior is added.
The previous wording-only correction shortens #1A's three bullets, keeping its
heading and scope unchanged. Every other HTML byte stays exact.

The previous correction adds the agreed retry bullet to #5F and removes only
the resolved early-event delivery question from the open technical points.
No sequential inbox or change to the pending EMKG/GWG billing scope is added.

The previous correction maps release to identity.created and payment to
payload.paidAt in #5F, and specifies the release-time semantics in #8C.
Remove the resolved timestamp question and the contract/rollout question
already confirmed as validated by the user. No technical architecture question
remains; the pending business question is untouched.

The latest correction mirrors the architect's Confluence edit: add only the
specific CancelApplicationUseCase link in #1C's second bullet. Its wording,
header and all other HTML stay verbatim. The repository skill sources now
require direct use-case/diagram references in changed bullets, not merely
generic parent links in headers; no personal-skill deployment was performed.

## Verbatim-preserved sections

Complete rows: **#2, #7b**.

All 17 unaffected lettered sections:
**#1B, #2A, #3A, #3B, #3D, #3F, #3G, #4A,
#5B, #5C, #5D, #5E, #6A, #6B, #7aA, #7bA, #8A**.

The raw-HTML comparison also preserves all four structured macros, architect
review markers, still-accurate paragraphs, the separate billing feature-flag
footer, original scope note and attachment metadata. In particular there is
no incidental #2/#4A/#4C/#6B/#7aA rewrite or unrelated OpenAPI/event-envelope schema rewrite.
The exact machine record is [preservation.json](preservation.json).

## Decisions, scope and release

D5 is superseded by event-based milestones with explicitly accepted
asynchronous/empty/historical display. B4 no longer requires a matching lookup.
D10 adds application cancellation publication on invoice expiry and successful
handling of automatic cancellation requests for already-canceled invoices.
Other D/B decisions remain unchanged, including B20's unresolved
fee mappings and activation block.

Financial ownership, creation flags, draft edit/release APIs, PAMS employee
tenant scope, NE behavior, initial document submission and input/document
billing-created compatibility remain unchanged. No retroactive invoices,
fabricated timestamps, public audit API or billing lookup is introduced.

Deploy Billing's handling of automatic cancellation requests for already
CANCELED invoices before expiry-triggered application cancellation publication.
Retain the already agreed contract/reader rollout before AUDIT
publication; billing-created is emitted at draft creation, not release.
The newly identified reporting reader also needs a compatibility check before
AUDIT publication; no new audit reporting behavior is assumed.

## Validation and diagram deferral

Raw block checks verify exactly 17 changed and three removed lettered sections,
17 verbatim sections and two verbatim complete rows. The authorized helper
safeguards passed all 64 workspace tests. Artifact check output is recorded in
[validation.md](validation.md).

Draw.io and rendering.json remain byte-identical to v2; the drawing still
depicts the superseded lookup. The current v3 PNG is a pre-existing empty file.
No diagram artifact was modified under the user's no-regeneration instruction.
The retained diagram still has marker #10, which no longer has an HTML row.
The HTML carries the existing diagram-deferral notice. The user approved the
architecture on 2026-12-16 as **Approved (diagram deferred)**, not a fully
diagram-synchronized Ready bundle; the requested HTML and copy-ready delta
are complete. No rendering, application implementation,
publication, registry change, skill deployment, staging or commit is performed.
