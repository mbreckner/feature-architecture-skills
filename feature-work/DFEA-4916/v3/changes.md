# DFEA-4916 - Changes in v3

D5/B4: replace audit billing lookup with nullable event-based invoice milestones and optimistic employee links; D10: publish application cancellation on invoice expiry and have Billing successfully handle requests when the invoice is already canceled. Remove #3H/#10B; change only #1C/#3E/#5A/F/G/#6C/#8B/#9A/B and dependent metadata/references. All 26 unaffected lettered sections remain verbatim. Existing draw.io/PNG retained; semantic diagram update deferred by user request.

Baseline: the user's edited v2, registered after explicit adoption and the
separately approved two-tag XHTML repair. Those baseline repairs are not
functional v3 changes. V1 and the registered v2 remain unchanged.

## Exact partial-update index

Use [changed-sections.md](changed-sections.md) for the exact replacement HTML,
component-cell edits and affected detail/mapping blocks. Delete only the two
named removed subsections; keep the remaining identifiers stable.

| FA point | Status | Before -> after |
|---|---|---|
| #1C | Changed | Expiry suppresses application-canceled publication -> publish the real cancellation and retain terminal guards. |
| #3E | Changed | If an automatic cancellation request finds the invoice already CANCELED, finish successfully without changing it or issuing another correction; invoice-ID/UI repeats remain rejected. |
| #3H | Removed | Withdraw the new audit source-reference public billing lookup. |
| #5A | Changed | No audit invoice fields -> nullable release/payment milestones with accepted optimistic and historical behavior. |
| #5F | Changed | Synchronous billing lookup -> created/paid event readers with idempotent matching and reliable early-event preparation. |
| #5G | Changed | Actual matched invoice status -> timestamp precedence, optimistic DRAFT, and invoice-banner suppression when AuditCase is CANCELED. Manual expiry retains the milestone. |
| #6C | Changed | Agreement-only manual baseline wording -> employee source-reference links across legal bases/origins, without existence confirmation; empty/canceled/expired cases keep their links. |
| #8B | Changed | Audit adds no invoice reader -> add paid reader only, not expired/document-uploaded. #8C already names the created reader. |
| #9A | Changed | Lookup included in release scope -> remove it; describe ungated optimistic employee milestones/links without changing financial activation. |
| #9B | Changed | Deploy lookup/client before audit reads -> deploy Billing's handling of automatic cancellation requests for already-CANCELED invoices before application expiry publication. |
| #10B | Removed | Withdraw the lookup-specific technical client grant; employee grants stay unchanged. |
| #3/#5/#10 Component cells | Changed metadata | Remove only obsolete public-API/billing-client/service-client scope labels. |
| Dependencies/open technical points/AK mappings | Required dependent updates | Replace withdrawn lookup preparation/references with milestone timestamp/delivery preparation and cancellation references. |
| Diagram notice | Added disclosure | Explicitly identify the unchanged v2 drawing as deferred context, not the current v3 design. |

No lettered subsection was added. At the user's request, #3E was further
simplified in plain language; this wording-only adjustment does not change its
functional scope. No otherwise unchanged subsection was reworded.

## Verbatim-preserved sections

Complete rows: **#2, #4, #7a, #7b, #11**.

All 26 unaffected lettered sections:
**#1A, #1B, #2A, #3A, #3B, #3C, #3D, #3F, #3G, #4A, #4B, #4C,
#5B, #5C, #5D, #5E, #6A, #6B, #7aA, #7aB, #7bA, #8A, #8C, #8D,
#10A, #11A**.

The raw-HTML comparison also preserves all four structured macros, architect
review markers, still-accurate paragraphs, the separate billing feature-flag
footer, original scope note and attachment metadata. In particular there is
no incidental #2/#4/#6B/#8C rewrite and no new OpenAPI/event-envelope wording.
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

## Validation and diagram deferral

Raw block checks verify exactly nine changed and two removed lettered sections,
26 verbatim sections and five verbatim complete rows. The authorized helper
safeguards passed all 64 workspace tests. Artifact check output is recorded in
[validation.md](validation.md).

Draw.io, PNG and rendering.json are byte-identical to v2 under the user's
explicit no-regeneration instruction. They still depict the superseded lookup.
The HTML carries a visible notice. The version remains **Draft** rather than
claiming a fully diagram-synchronized Ready bundle; the requested HTML and
copy-ready delta are complete. No rendering, application implementation,
publication, registry change, skill deployment, staging or commit is performed.
