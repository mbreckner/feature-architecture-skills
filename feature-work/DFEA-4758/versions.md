# DFEA-4758 - Architecture versions

<!-- feature-work:versions:start -->
| Version | Created | Input snapshot | Changes | Approval | Status |
|---|---|---|---|---|---|
| [v1](v1/) | 2026-11-25T16:00:26+01:00 | [3f5a176bf8ff](v1/sources/manifest.json) | Initial diagram and decision documentation for the approved published architecture at revision 352; preserve markers 1-14, add minimal Register UI caller adaptation 15 and Release 16; incorporate confirmed B1/B2/B6 corrections and exclude DFEA-4916 and ignored B3/B5 review concerns.<br/>In-place correction 1: User explicitly requested: no you cand directly make the changes in v1, no new version needed here. Correct the existing diagram outputs: PAMS profiles outside Prezius, remove the generic explanatory legend, and show the already-approved version-changed events including the four named omissions. Approved requirements and business decisions remain unchanged.<br/>In-place correction 2: User requested in-place v1 arrow color correction: orange (#ff9c51) for changed event-version/REST edges, blue (#518ad6) for new publish/consume/call edges, grey (#666666) for unchanged edges.<br/>In-place correction 3: User reviewed all decisions one by one and requested keeping only the 7 genuine architecture decisions (renumbered D1-D7) and removing non-decisions and B1-B6 in v1. | 2026-11-25: user explicitly selected approve-and-generate-v1: Approve the completed assessment and decisions; generate v1 draw.io, rendered PNG and matching documentation. Approval covers D1-D16, source revision 352, confirmed markers 15/16, B1/B2/B4/B6 resolved and B3/B5 explicitly ignored; DFEA-4916 excluded. | Superseded Draft |
| [v2](v2/) | 2026-12-10T13:30:03+01:00 | [408f4a8f66b2](v2/sources/manifest.json) | AK2.2: local GP-group projection, own-GP StartOptions metadata, enum-based UI filtering and backend office validation. AK3.4: approved registration contract snapshots, Input retrieval and external-only Output grouping. Functional changed points #1B #2A #2B #2F #3E #3F #4bB #8A #9; add #2I #8D #10C. Preserve all other descriptions against published revision 440; only the explicitly approved FF? metadata normalization is nonfunctional. Include independent partial-update blocks. | User explicitly requested "Ok please execute the plan" and architecture generation with exact changed-section output and unchanged wording preservation; after local history clarification selected create-next-v2. Approval covers the confirmed plan, D17/D18 and B7/B8, published revision 440, existing changed points #1B #2A #2B #2F #3E #3F #4bB #8A #9, added #2I #8D #10C, and the separately selected approve-ff-only metadata exception. Preserve v1; generate local FA artifacts and partial-update guide, not application code or Confluence publication. | Draft |
<!-- feature-work:versions:end -->

## Notes

Local versions are independent of Confluence attachment revisions.

<!-- fa-v2-points:start -->
## v2 exact FA change overview

**Functional existing changes:** #1B, #2A, #2B, #2F, #3E, #3F, #4bB, #8A, #9.
**Added subsections:** #2I, #8D, #10C.

**Verbatim-preserved existing subsections:** #1A, #2C, #2D, #2E, #2G, #2H,
#3A, #3B, #3C, #3D, #4aA, #4aB, #4aC, #4aD, #4aE, #4aF, #4bA,
#5A, #5B, #5C, #5D, #6A, #7aA, #7aB, #7aC, #7aD, #7bA, #8B, #8C,
#10A, #10B, #11A, #11B, #11C, #13A, #13B.

**Approved formatting exception:** all 16 FF? cells use Yes/No; #3's existing
`(only C,D)` annotation is relocated. Rows #4a, #5, #6, #7a, #7b, #11, #12,
#13 and #14 are functionally unchanged with byte-identical descriptions, but
their FF? metadata is normalized; no entire normalized row is claimed
byte-unchanged.

Baseline: captured published revision 440. v1 remains an unchanged Superseded
Draft. See [v2 changes](v2/changes.md), [exact comparison](v2/changes.json) and
[independent copy/paste blocks](v2/section-updates.md).
<!-- fa-v2-points:end -->
