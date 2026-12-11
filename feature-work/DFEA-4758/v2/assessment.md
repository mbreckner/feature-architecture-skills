# DFEA-4758 - Impact assessment for v2

Scope: the agreed AK2.2/AK3.4 delta against the captured published FA,
page revision **440**. The user selected the next local version **v2**;
v1 remains an immutable Superseded Draft. Application repositories and
Confluence pages remain read-only.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| #1 - Common | The final contract can belong to an application or its resulting registration. | AK3.4 |
| #2 - Application backend | Persist the partner's EMK group and enforce it for agreement-office selection. | AK2.2 |
| #3 - Application UI | Filter the existing office selection for the authorized partner, including renewal entry. | AK2.2 |
| #4b - Register UI | Reuse employee document management and partner Output retrieval for agreements. | AK3.4 |
| #8 - Input backend | Retain an approved contract snapshot on the registration without moving the original. | AK3.4 |
| #9 - Input UI | Show and download registration contract snapshots through the existing employee document view. | AK3.4 |
| #10 - Document service | Publish external contract snapshots in the registration's Output dossier group. | AK3.3, AK3.4 |

All other component scope, authorization, lifecycle, billing, migration and
release behavior stays as described in the published baseline.

## Architecture decisions

### D17 - Local group projection and enum-based office selection

**Decision:** Persist the Datahub EMK group in Application. Supply the authorized
partner's own group with the existing StartOptions response, filter the existing
office enum in the UI and validate the office in the backend.

**Alternative considered:** A new GP-filtered ControlOffice endpoint, or opening
the BusinessPartner list to an authorized-partner subset.

**Rationale / trade-off:** Reuses the existing GP read path without another
endpoint or exposing an employee-only partner list. The backend remains
authoritative when UI data becomes stale.

**Status:** Agreed by the user; see the root decision ledger and approval record.

### D18 - Registration contract snapshot

**Decision:** Copy the approved contract file set from the application to the
registration context on creation and application-based renewal. Retain the
original, previous snapshots and per-file internal/external classification.

**Alternative considered:** Keep only a link to the originating application
context and resolve the latest renewal source at read time.

**Rationale / trade-off:** Extra file storage preserves existing registration
navigation and isolates approved evidence from the application context.
Provenance and stable copy identities are necessary for retries and late events.

**Status:** Agreed by the user; no new registration-event payload is required.

## Business clarifications

| ID | AKs | Agreed clarification |
|---|---|---|
| B7 | AK2.2 | Map F to BAZG, N to NE and other/missing EMK-group codes to BOTH. Retain existing EMK-role/onboarding eligibility. |
| B8 | AK3.3, AK3.4 | Keep intern/extern. EMK can read either contract copy; GP sees only external files in Output. Do not force all final contracts to become external. |

No new business or architecture question remains open for this delta.
Earlier v1 decisions and inputs remain preserved; their historical IDs are not
renumbered or reused.

## Exact output scope and preservation

Functional changes: **#1B, #2A, #2B, #2F, #3E, #3F, #4bB, #8A, #9**.
Added subsections: **#2I, #8D, #10C**. Row #9 is append-only.

Every existing paragraph, heading, link, review marker and unaffected subsection
is carried forward verbatim. The published revision 440, rather than local
v1's older revision 352, is the authoritative wording/numbering baseline.
The partial-update guide supplies only the required replacements/additions.

**Explicit formatting-only exception:** The user selected `approve-ff-only`.
Normalize the existing FF? values to Yes/No in all 16 rows and relocate #3's
existing `(only C,D)` annotation outside its FF cell. Keep existing descriptions
unchanged except the functional allowlist; do not reformat number cells or
change flag coverage. Record metadata normalization separately from functional
changes and do not call entire normalized rows byte-unchanged.

Keep the published diagram's attachment identity, macro ID and actual
attachment revision 13. Local v2 does not establish a new attachment revision.
Diagram changes are limited to the required integration scope and any routing
needed for a valid matching preview; no legend or new release policy is added.

## Evidence and limitations

The review reuses the session's verbatim feature page, current diagrams,
selected use-case captures, confirmed user choices and recorded local code
baselines. The active source manifest remains partial for explicitly scoped,
nonblocking migration/unrelated-page omissions.

Code baselines are not asserted to be latest master or production. The
documented generic publication flow is a prerequisite where absent from the
inspected checkout; this review does not claim that other features have
implemented it. No application code, architecture repository model or
Confluence content is modified.

The recorded Common checkout also has no NE codes for application form/proof
documents. Original-feature NE document support must be verified before
implementation/release; this delta does not invent codes or alter unrelated
baseline sections.
