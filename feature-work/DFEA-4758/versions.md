# DFEA-4758 - Architecture versions

<!-- feature-work:versions:start -->
| Version | Created | Input snapshot | Changes | Approval | Status |
|---|---|---|---|---|---|
| [v1](v1/) | 2026-11-25T16:00:26+01:00 | [3f5a176bf8ff](v1/sources/manifest.json) | Initial diagram and decision documentation for the approved published architecture at revision 352; preserve markers 1-14, add minimal Register UI caller adaptation 15 and Release 16; incorporate confirmed B1/B2/B6 corrections and exclude DFEA-4916 and ignored B3/B5 review concerns.<br/>In-place correction 1: User explicitly requested: no you cand directly make the changes in v1, no new version needed here. Correct the existing diagram outputs: PAMS profiles outside Prezius, remove the generic explanatory legend, and show the already-approved version-changed events including the four named omissions. Approved requirements and business decisions remain unchanged.<br/>In-place correction 2: User requested in-place v1 arrow color correction: orange (#ff9c51) for changed event-version/REST edges, blue (#518ad6) for new publish/consume/call edges, grey (#666666) for unchanged edges.<br/>In-place correction 3: User reviewed all decisions one by one and requested keeping only the 7 genuine architecture decisions (renumbered D1-D7) and removing non-decisions and B1-B6 in v1. | 2026-11-25: user explicitly selected approve-and-generate-v1: Approve the completed assessment and decisions; generate v1 draw.io, rendered PNG and matching documentation. Approval covers D1-D16, source revision 352, confirmed markers 15/16, B1/B2/B4/B6 resolved and B3/B5 explicitly ignored; DFEA-4916 excluded. | Draft |
<!-- feature-work:versions:end -->

## Notes

Local versions are independent of Confluence attachment revisions.
