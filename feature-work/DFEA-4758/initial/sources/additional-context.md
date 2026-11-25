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
