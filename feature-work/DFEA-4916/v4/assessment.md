# DFEA-4916 - Impact assessment for v4

The employee must select the fee rubric for a manual-audit invoice in the
existing cost-edit dialog before releasing it. B20 is resolved by AK6.8 and
the user's 2026-12-16 decisions. The approved local v3 is the incremental
architecture baseline; current feature-page revision 141 supplies the updated
requirements. This is not a full synchronization of the published cell.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| #3 - prezius-billing-service | Create an initially unassigned audit draft, retain its legal basis, and validate the employee's fee selection before release. | AK6.2, AK6.3, AK6.8 |
| #4 - prezius-billing-ui | Offer the applicable rubrics in the same dialog as the audit costs and require a saved selection before release. | AK6.2, AK6.3, AK6.8 |
| #5 - prezius-audit-service | Remove only the obsolete fee-mapping activation reference; invoice milestones and audit behavior do not change. | AK5.3, AK6.9 |
| #9 - Release | Retain the existing creation flag and explicit activation; replace the unresolved-mapping block with valid option configuration and release-time selection. | AK6.8 |

## Architecture decisions

### D8 - Retain the audit's legal basis for later financial validation

**Decision:** Persist the existing event's legalBasis in AuditBilling. MANUAL
remains the subtype's invariant; origin is not stored. Use the retained basis
to select the allowed fee rubrics when reading/editing the draft and releasing
the invoice. Persist the selected auditFeeRubric as the financial fact.

| Alternative | Benefit | Trade-off |
|---|---|---|
| Retain legalBasis; resolve allowed rubrics from configuration | Validates the later employee choice without a new online audit dependency. | A justified classification snapshot and storage migration. |
| Snapshot the allowed rubrics when creating the draft | Avoids retaining legalBasis. | Duplicates configuration and freezes the options until an explicit refresh/migration. |

**Rationale:** The old transient-only treatment no longer supports selection
after creation. The user explicitly selected retained legalBasis. No new
public audit API, event field or integration is required.

**Status:** Agreed 2026-12-16; supersedes D8's v2/v3 choice.

### D6 - Existing dialog retained

Keep the ALVA-286 edit-draft dialog and single existing position. The new
selection applies to AUDIT only; APPLICATION rubrics remain read-only.
No position is added or removed, and no new dialog or invoice detail view is
introduced.

## Business clarifications

### B20 - Fee rubric selected by the employee

The manual-audit draft starts at CHF 0 with no selected auditFeeRubric.
Selection is required in the same dialog as the cost change and must be
validated again on release; a caller cannot bypass the requirement by
invoking the release endpoint directly. Even singleton lists require the
employee's selection, not an automatic creation-time default.

| Retained legal basis | Allowed FeeRubric values |
|---|---|
| EMKG | REGISTRATION_RENEWAL_MELTERS_LICENCE (531000672), PROFESSIONAL_LICENSE_TRADER (531000677), PURCHASE_MELTING_GOODS (531003332), HALLMARKING (531000409) |
| GWG | BANK_TRADE_FEES (531003330) |
| AGREEMENT | HALLMARKING (531000409) only; explicitly selected by the user because AGREEMENT is a separate domain value. |

All five material numbers already exist in the inspected billing FeeRubric
enum. The 30-day audit payment period, financial ownership, tenant permissions,
cancellation and invoice-event contracts remain unchanged.

**Status:** Resolved. No new business or architecture question blocks this
fee-selection scope.

## Exact HTML change allowlist

Change only these existing lettered sections:

| FA point | Smallest necessary change |
|---|---|
| #3A | Replace creation-time rubric assignment with nullable draft selection and retained legalBasis; document allowed options, release invariants and storage/legacy-draft handling. |
| #3C | Add feeRubric to the AUDIT draft-position update and allowedFeeRubrics to its position read; validate against retained legalBasis, keep APPLICATION inputs compatible, and enforce a valid saved selection before SAP publication. |
| #3D | Retain CHF 0 draft creation and persist legalBasis without assigning a rubric; replace the open placeholder with employee selection. Keep cancellation/deletion untouched. |
| #4B | Add the required AUDIT selector to the existing cost dialog; offer four EMKG choices and the agreed single GWG/AGREEMENT choices. Keep APPLICATION behavior and the separate release confirmation. |
| #5A | Replace only the stale reference to the unresolved fee-rubric activation block; no audit milestone, banner or state change. |
| #9A | Configure approved allowed-rubric lists rather than one automatic rubric; retain the creation flag/explicit activation, require deployed backend/UI support, and block release rather than creation when the employee has not selected a rubric. |

Dependent non-numbered changes are limited to the scope note, its v4
diagram-reference wording, #3C OpenAPI body/guard descriptions, B20/open
business-question text, the AK6.2/AK6.3 and AK6.8 mapping rows, and the directly
affected configuration/documentation references. Link each changed use-case
name to its existing specific Confluence page.

Preserve every other row/subsection, still-accurate paragraph, review marker,
event macro and actual diagram attachment metadata verbatim. No FA identifier
is added or removed. In particular #3B/#3E/#3F/#3G, #4A/#4C, #5B-G, #9B and
all application, input, Kafka and document-service rows remain unchanged.

## Source comparison and scope boundaries

Compared with the inherited revision 35, revision 141 explicitly expands AK6.8
to EMKG/GWG and supplies the five material numbers. The expanded creation
scope itself was already agreed in B18; the v4 functional delta is the
employee selection, retained context and removal of B20's activation block.

The other source edits do not reopen the approved architecture: removed AK4.1
was already assigned to DFEA-4758 under B1; AK5.8's filtered navigation,
AK6.2's single-position editing, REQUESTED/CANCELED terminology in AK6.3,
AK6.4/AK6.6/AK6.7 and the source backlink are already covered by v3 and its
decisions. AK6.0 removes the answered SAP note.

AK5.6 now lists DE/FR/IT/EN form URLs. They are source evidence for the existing
input-form documentation action, not an authorized #7b rewrite in this
B20-only version. Keep that FA block verbatim and make the available URLs
visible in documentation follow-up; do not report them as a missing v4 source.

## Artifact and approval scope

The user selected updated architecture HTML and documents only. Create no new
draw.io, diagram-export HTML or PNG, and do not copy the existing source/preview
into v4. Retain the existing diagram attachment macro verbatim.

V3 is Approved (diagram deferred) with a protected snapshot. Its source still
shows the removed lookup/#10 and its preview is empty; v4's B20 delta introduces
no new component or integration and does not repair that pre-existing
limitation. V4 is to be approved in the same explicit diagram-deferred form,
not falsely marked fully validated Ready or published.

The user separately authorized restoration of v3's cached PNG/XLSX inputs from
the protected v2 copies. Both restored input fingerprints exactly match v3's
original approval; no v3 architecture HTML/draw.io/PNG output changed.

Supporting current user decisions: [sources/additional-context-v4.md](sources/additional-context-v4.md).
