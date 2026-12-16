# DFEA-4916 - Changes in v4

Compared with [approved v3](../v3/), with diagram validation deferred.
B20 is resolved: MA selects an allowed audit fee rubric in the existing
cost-edit dialog before release. Billing retains legalBasis for later
validation (D8). EMKG has four choices, GWG BANK_TRADE_FEES only, and the
separate AGREEMENT value HALLMARKING only.

## Exact FA delta

| FA point | Status | Before -> after | Related |
|---|---|---|---|
| #3A | Changed | Rubric assigned from creation-time configuration -> nullable draft selection, retained legalBasis, explicit allowed lists and mandatory valid selection at release. No origin snapshot. | AK6.8, B20, D8 |
| #3C | Changed | Cost-only draft update and read-only rubric -> required AUDIT feeRubric with costs, nullable selection/allowedFeeRubrics read, repeated release validation and selected SAP material. APPLICATION input/behavior stays compatible. | AK6.2, AK6.3, AK6.8, B20, D6/D8 |
| #3D | Changed | Open creation-time rubric -> CHF 0 draft with retained legalBasis and unassigned rubric, selected later by MA. Cancellation/deletion and publication timing stay unchanged. | AK6.8, B18/B20, D8 |
| #4B | Changed | Read-only rubric in the cost dialog -> required AUDIT selector in that same dialog, four EMKG choices and single GWG/AGREEMENT choices; saved selection required before release. APPLICATION stays read-only. | AK6.2, AK6.3, AK6.8, B20, D6 |
| #5A | Consequential wording | Reference to unresolved fee-rubric activation block -> reference to retained flag/explicit creation activation in #9A. Audit behavior is unchanged. | B20 |
| #9A | Changed | One approved automatic rubric/unresolved-mapping activation block -> valid configured allowed lists, deployed backend/dialog support and employee selection at release. Existing flag and explicit activation remain. | AK6.8, B18/B20 |
| #3, #4, #5, #9 | Changed roll-up | Parent descriptions change through the sections above; every component/feature-flag metadata cell remains unchanged. | Same as child sections |

No row or lettered section is added or removed. Full point inventory and
raw-byte preservation checks: [preservation.json](preservation.json).
Copy-ready actual replacements: [changed-sections.md](changed-sections.md).

## Verbatim-preserved FA points

Complete rows: **#1, #2, #6, #7a, #7b, #8, #11**.

All 28 unaffected lettered sections:
**#1A, #1B, #1C, #2A, #3B, #3E, #3F, #3G, #4A, #4C,
#5B, #5C, #5D, #5E, #5F, #5G, #6A, #6B, #6C,
#7aA, #7aB, #7bA, #8A, #8B, #8C, #8D, #9B, #11A**.

Unchanged paragraphs within the six affected sections, all review markers,
both audit-event code macros and the draw.io macro remain verbatim.
Only the existing #3C OpenAPI body/guard text changes in its code macro;
its macro ID and parameters remain unchanged.

## AKs, business answers and decisions

Current feature revision 141 supplies AK6.8's expanded EMKG/GWG scope and the
five material numbers. Expanded MANUAL creation was already agreed in B18;
the new functional change is employee selection before release and the
retained context needed to validate it. AK6.2/AK6.3 remain the edit/release
lifecycle, now including the AUDIT rubric.

B20 replaces the explicitly deferred v2/v3 mapping block. B5/B17/B18 and D1
receive only directly dependent scope clarification; financial ownership,
single-position/CHF 0 cost model and existing creation activation remain.
D6 retains the same dialog, with the AUDIT selector added.
D8 changes from transient-only context to persisted legalBasis; the alternative
allowed-set snapshot was considered and not selected. No new audit lookup,
API integration, event field or enum value is introduced.

Other source edits in revision 141 do not reopen the approved architecture.
The [assessment](assessment.md) records the full changed-AK comparison.
AK5.6's newly supplied form URLs are available for the existing #7b
documentation action; that FA block remains verbatim in this B20-only delta.

## Documentation and release

Update the linked billing domain/status, audit-invoice creation, draft
read/update/release, UI and allowed-rubric configuration descriptions as
specified in [documentation-updates.md](documentation-updates.md).
Preserve APPLICATION request compatibility and invoiceVersion/tenant guards.
Validate the saved AUDIT selection again before invoice/SAP/notification
publication, using the selected rubric's material number.

Keep DFEA_4758_AGREEMENTS and explicit per-basis creation activation.
Deploy context storage, draft APIs/validation and the updated dialog before
enabling creation. Missing employee selection blocks release, not an otherwise
enabled draft creation. No new release interpreter or Kafka rollout is added;
v3's event/consumer and cancellation dependencies remain unchanged.

## Artifact and approval scope

V3 was explicitly approved with diagram validation deferred. The user also
authorized restoration of its original cached PNG/XLSX inputs from v2;
the recovered inputs match its original approval fingerprint exactly.
That repair is not a v4 business/FA change, and v3's architecture
HTML/draw.io/PNG outputs remain unchanged.

V4 creates updated architecture description HTML and documents only. No new
draw.io, diagram-export HTML or PNG is generated or copied. The existing
diagram attachment metadata is retained without fabricating a new revision.
The source's old lookup/#10 and empty v3 preview remain deferred limitations;
approval does not claim a fully synchronized Ready bundle or publication.

## Output-only correction - 2026-12-16

The user confirmed there will be no existing AUDIT invoices. Remove only the
unnecessary historical-default/reconciliation wording in #3A and #9A and the
matching documentation action; keep APPLICATION compatibility and ordinary
release validation unchanged.

The user also requested removal of the complete Open technical architecture
points, Resolved business clarification and documentation, and
Acceptance-criteria mapping detail sections from the architecture HTML.
Their removal instructions are mirrored in changed-sections.md and
documentation-updates.md; no obsolete replacement block is retained.

All other HTML bytes, numbered rules, code/draw.io macros and review markers
are unchanged from the initially approved v4. Approved assessment, sources,
decisions and all previous versions remain immutable. This corrects the
current v4 in place, retaining its explicit diagram-deferred approval; no
new version, diagram or preview is created.
