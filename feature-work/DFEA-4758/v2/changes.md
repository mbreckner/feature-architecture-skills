# DFEA-4758 - Changes in v2

Baseline: captured published FA revision **440**, not the older local v1.

**Functional changes:** #1B, #2A, #2B, #2F, #3E, #3F, #4bB, #8A, #9.

**Added subsections:** #10C, #2I, #8D.

**Verbatim-preserved existing subsections:** #1A, #2C, #2D, #2E, #2G, #2H, #3A, #3B, #3C, #3D, #4aA, #4aB, #4aC, #4aD, #4aE, #4aF, #4bA, #5A, #5B, #5C, #5D, #6A, #7aA, #7aB, #7aC, #7aD, #7bA, #8B, #8C, #10A, #10B, #11A, #11B, #11C, #13A, #13B.

**Formatting-only exception:** all 16 FF? cells use Yes/No; #3's existing `(only C,D)` annotation is relocated. Component/number cells and existing description wording are unchanged. Entire normalized rows are not reported as byte-unchanged.

See [section-updates.md](section-updates.md) for independent copy/paste blocks.

## Exact FA point inventory

| FA point | Status | Kind | Before -> after / note |
|---|---|---|---|
| #1 | Changed | functional-roll-up | Published row with lowercase FF? metadata. -> Approved FF? normalization and the listed functional subsection changes. |
| #2 | Changed | functional-roll-up | Published row with lowercase FF? metadata. -> Approved FF? normalization and the listed functional subsection changes. |
| #3 | Changed | functional-roll-up | Published row with lowercase FF? metadata. -> Approved FF? normalization and the listed functional subsection changes. |
| #4a | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #4b | Changed | functional-roll-up | Published row with lowercase FF? metadata. -> Approved FF? normalization and the listed functional subsection changes. |
| #5 | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #6 | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #7a | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #7b | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #8 | Changed | functional-roll-up | Published row with lowercase FF? metadata. -> Approved FF? normalization and the listed functional subsection changes. |
| #9 | Changed | functional-roll-up | Published row with lowercase FF? metadata. -> Approved FF? normalization and the listed functional subsection changes. |
| #10 | Changed | functional-roll-up | Published row with lowercase FF? metadata. -> Approved FF? normalization and the listed functional subsection changes. |
| #11 | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #12 | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #13 | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #14 | Changed | formatting-only | Published row with lowercase FF? metadata. -> Approved FF? normalization; description is byte-identical. |
| #1A | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #1B | Changed | functional | Contract type supports the application context only. -> Also support the registration context; preserve role, codes and other settings. |
| #2A | Changed | functional | Business partner projection has no EMK group. -> Persist non-null ControlOfficeGroup with the agreed default/backfill. |
| #2B | Changed | functional | Agreement creation checks office eligibility but not the GP group. -> Also validate the office against the GP group and existing renewal constraints. |
| #2C | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #2D | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #2E | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #2F | Changed | functional | StartOptions response has no GP-group metadata. -> Add the authorized GP's group to the existing response; keep the BP list closed to GP. |
| #2G | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #2H | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #3A | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #3B | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #3C | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #3D | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #3E | Changed | functional | Enum-based office dropdown excludes BAZG/ZEMK, without a GP-group filter. -> Filter the same list by the GP group; keep existing tile text and exclusions. |
| #3F | Changed | functional | Deeplink modal preselects the office and restricts its tenant. -> Also intersect the selection with the GP group; keep preselection/open-application rules. |
| #4aA | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #4aB | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #4aC | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #4aD | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #4aE | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #4aF | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #4bA | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #4bB | Changed | functional | Agreement detail scope is generic. -> Specify existing EMK Input and GP Output document actions for contract retrieval. |
| #5A | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #5B | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #5C | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #5D | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #6A | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #7aA | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #7aB | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #7aC | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #7aD | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #7bA | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #8A | Changed | functional | Input consumes registration-created but not registration-updated for contracts. -> Add the existing updated-event consumer for agreement renewals only. |
| #8B | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #8C | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #10A | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #10B | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #11A | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #11B | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #11C | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #13A | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #13B | Unchanged | none | Existing block. -> Verbatim unchanged. |
| #10C | Added | functional | Contract-copy publication/grouping is not specified. -> Use the existing external-file pipeline and registration business-ID dossier group. |
| #2I | Added | functional | No group synchronization scope is described. -> Map Datahub EMK group and backfill/refresh it through existing synchronization. |
| #8D | Added | functional | No approved registration contract snapshot is defined. -> Copy approved contracts with provenance/classification, stable retries and read-only history. |

## Scope and compatibility

D17/D18 and B7/B8 are agreed. No new event version, enlarged registration payload, service, permission or release policy is introduced. Existing publication prerequisites are not claimed implemented.

v1 and its input snapshots remain untouched. The published baseline's current numbering and architect edits are retained; older v1 differences are not misclassified as this two-AK delta.

## Artifact handling

The native source and preview are local artifacts. The draw.io macro retains the actual captured attachment revision 13; after uploading the edited attachment, set the macro to the actual returned revision. No Confluence publication is performed.
