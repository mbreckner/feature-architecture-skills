# Additional user context

Captured: 2026-11-25.

Feature: https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758

> I have already described the feature architecture in this feature, the only thing that is missing is the diagram, please generate it. And also document all the architecture decisions that are taken here (ask me if you dont know what I mean by that)

This clarifies the deliverables; it does not override an acceptance criterion.
The published architecture is the intended design baseline, not an invitation
to redesign the feature or implement it. Record its architectural choices,
sources, consequences and unresolved points without inventing retrospective
justifications or attributing new approvals to the user.

The published page contains an older architecture attachment, revision 2.
Its markers do not match the current architecture table. Treat it as captured
source material, not as the requested finished diagram.

## First review interaction - 2026-11-25

The user selected:

- `release=preserve-4758-confirm-name`: use `DFEA_4758_AGREEMENTS` with
  Application UI C/D and Order backend coverage.
- `register_ui=minimal-caller-adaptation`: add the required Register UI caller
  adaptation as architecture row 15, with Release as row 16.
- `defer_source_questions=What is documented deferral of B1-B6?`
- `approval=discuss-first`.

The question about deferral is not acceptance of a deferral. No business rule
was resolved or overridden, and no approval to generate v1 was given.

## Second review interaction - 2026-11-25

The user stated:

> B1 - is fixed, logic was reverted
> B2 - I meant the column BCMP from the migration xlsx file. I have clarified it by saying controlOffice = Value from column "BCMP". Should be fixed
> B3 - where is Agreement.getByCode() used?
> B4 - DFEA-4916 can be ignored in this feature
> B5 - I dont understand this point
> B6 - Fixed to prezius_%NE_@agreement-registration

B1, B2 and B6 clarify/correct the architecture wording, not the AKs. They
were verified in feature-page revision 352, captured separately without
overwriting revision 349. All 15 required feature attachments were unchanged
and were reused after comparing actual revisions.

B4 is an explicit scope decision superseding the earlier proposal to treat
DFEA-4916 as dependency/reconciliation evidence. Preserve its captured files
as excluded history, but ignore that feature for this architecture.

B3 is a code-usage question, investigated in
`agreement-type-code-usage.md`. B5 requests an explanation, not acceptance of
a deferral or a new requirement. Neither statement approves version generation.

## Follow-up approval prompt - 2026-11-25

The coordinator reported the test-only local usage of
`AgreementType.getByCode()` and explained that B5 referred to the existing
AK2.1.A tile/dialog-text and AK2.5 invoice-link checklist comments, not a new
architecture requirement.

The user selected `discuss-before-generation`. No further correction or
approval was supplied. Keep diagram generation paused; do not treat that
selection as acceptance of a deferral or approval of the refreshed assessment.

## Final review-point dispositions - 2026-11-25

The user stated:

> B3: Ok can be ignored
> B5: Can be ignored as well

These are explicit instructions to ignore B3 and B5 in this architecture
review. Preserve the code-usage evidence and original Confluence comments as
history, but introduce no requirement, open question or blocker from either
point. These dispositions do not establish that the source copy work is
complete, modify shared code, or by themselves approve a numbered version.

## Explicit assessment and generation approval - 2026-11-25

In the final approval form, the user selected:

> approve-and-generate-v1
> Approve the completed assessment and decisions; generate v1 draw.io, rendered PNG and matching documentation

The approved scope preserves the published architecture and markers 1-14,
adds only the confirmed Register UI caller adaptation as 15 and Release as
16, uses the confirmed partial feature-flag coverage, and ignores DFEA-4916.
All B1-B6 dispositions and D1-D16 are part of the approved assessment.
This is actual approval to generate v1, not an inference from "continue" or
from the earlier individual review-point confirmations.
