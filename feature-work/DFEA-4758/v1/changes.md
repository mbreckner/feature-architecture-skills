# DFEA-4758 - Changes in v1

Initial diagram and decision documentation for the approved published architecture at revision 352; preserve markers 1-14, add minimal Register UI caller adaptation 15 and Release 16; incorporate confirmed B1/B2/B6 corrections and exclude DFEA-4916 and ignored B3/B5 review concerns.

## Baseline and agreed changes

This is the first local architecture version, based on the user's published
DFEA-4758 architecture at Confluence page revision 352. It replaces the
outdated source diagram, not the feature design. The current component IDs
1-14 are preserved; the attachment's older `1a`/`3a`/`9` scheme is not reused.

The user explicitly approved the assessment and D1-D16 on 2026-11-25 by
selecting `approve-and-generate-v1`.

| Change | Architecture IDs | Decision / criteria |
|---|---|---|
| Draw the existing service boundaries, affected backends/UIs and principal integrations. | 1-14 | D1-D13; the AK mapping remains in the published description. |
| Include only the required Register UI adaptation to the merged registration detail read. No wider agreement UI scope is added. | 15, with 4D | D6, D16; AK1.1, AK3.6. |
| State release separately and place flags only on the interpreting components. | 16, with 3C/D and 11C | D14; `DFEA_4758_AGREEMENTS`. |
| Retain the corrected disabled-button rule: an open application disables creation. | 3F | B1 resolved; AK1.6, AK2.6.B. |
| Retain migration mappings as values from spreadsheet columns, including BCMP for office. | 4F | B2 resolved; AK4.8.A. |
| Retain `prezius_%NE_@agreement-registration`. | 14 | B6 resolved; AK1.1.A. |
| Ignore DFEA-4916 rather than merge its different architecture or open points. | All | D15, B4 resolved. |
| Add no reverse-code-helper work or copy/checklist clarification scope. Preserve the investigation and source notes as history. | 1, 3 | B3 and B5 explicitly ignored by the user. |

No AK has been removed or reinterpreted. The source refresh from revision 349
to 352 corrected architecture wording for B1/B2/B6; the original capture and
all discussion history remain available.

## Diagram inventory and lifecycle states

This inventory was established before drawing. Containers are structural,
not new deployments.

| Element | Lifecycle state / color | Marker |
|---|---|---|
| Prezius application canvas; Autorisaziun external application container | Neutral gray; no lifecycle claim | None |
| One transparent dashed boundary for each involved SCS | Structural grouping | None |
| Application, Register, Audit, Billing, Input, Document, Order and Autorisaziun Permit backends | Existing, changed; orange | 2, 4, 5, 7, 8, 10, 11, 12 |
| Application, Audit, Input and Register UIs | Existing, changed; orange | 3, 6, 9, 15 |
| Shared common types and PAMS profiles | Existing, changed; orange document symbols | 1, 14 |
| All seven version-changed Application events and all three version-changed Registration events listed below | Existing, changed; orange hexagons | 13 |
| Application Approved event | Existing, unchanged; gray hexagon | None |
| Merged registration UI read interface | New interface on the existing Register backend; blue circle | 4 |
| Application UI/public reads, Register public read and Input UI interface | Existing, extended; orange circles | Owning backend ID |
| Audit UI interface | Existing, unchanged; gray circle | None |
| Feature-flag arrows on Application UI and Order backend only | Magenta release symbols | 16 |
| Newly added relationships (Register UI to merged UI read, Application-to-Audit deeplink, Order consuming Registration Created/Updated events and calling Register public API) | Blue (`#518ad6`), directed orthogonal connectors | 3, 4, 6, 11, 15 |
| Existing publisher/consumer relationships updated for new event versions or changed REST APIs | Orange (`#ff9c51`), directed orthogonal connectors | Owning component/event IDs |
| Existing approval integration and Audit UI read (no new version or API change) | Grey (`#666666`), directed orthogonal connectors | Existing context |

Outlined database glyphs identify existing persistent backends. A new
AgreementReference in Order does not introduce a new database. Document
Service has no database glyph. No database ownership is inferred for the
external Permit component. No services or storage deployments are added or
deleted.

The drawing includes every changed event contract. The preserved component
description remains the complete catalogue of versions and secondary
consumers; limiting secondary connections does not justify omitting a
version-changed event. Drawing an existing event does not introduce a new
event type, and browser deeplinking is not a backend-to-backend API call.

## HTML preservation and publication

The HTML contains only the architecture-cell fragment. Preserve the original
descriptions, existing code/status macros and manual acceptance-status notes.
Normalize the FF cells to English Yes/No, keep partial coverage explicit,
and append only the approved rows 15 and 16 and concise diagram/decision notes.

The existing Confluence diagram is named `dfea-4758-architecture`, with actual
captured attachment/macro revision **2**. The generated filename follows the
local artifact convention; local **v1** is unrelated to attachment revisions.
Import the new XML into that existing draw.io diagram, then use the actual
revision returned by Confluence after saving. Do not assume it is 1 or 3.
Replace only the architecture cell if using the matching HTML.

Nothing was published. No application, architecture-model, Kafka-registry or
PAMS repository was modified.

## Compatibility and release implications

- Preserve the source's separate FORWARD mandatory-office and BACKWARD
  enum-extension event stages. Producers traverse the specified intermediate
  versions; update final-version consumers in the agreed order. Do not replace
  this with a blanket consumer-first rule.
- Coordinate Register's merged UI read with the minimal caller adaptation in
  row 15, retaining typed responses and existing mark/licence detail components.
- The flag gates only Application UI C/D and Order C. Background projection
  synchronization, migration, authorization and contract-consumer upgrades
  are not implicitly gated.
- Retain the existing Order contract properties as the flag-off fallback.
  Remove only the two specified contract properties after flag contraction.
- Preserve the dry-run, atomic import/outbox and uncertain-outcome retry
  treatment recorded in D10; this task neither executes migration nor claims
  production readiness.

## Manual documentation changes

See [documentation-updates.md](documentation-updates.md) for the exact
domain, input/configuration, lifecycle, authorization and integration sections
to update manually. The approved decision snapshot is
[decisions.md](decisions.md); the root ledger retains the discussion history.

## Explicit in-place correction - 2026-11-25

The user requested moving PAMS profiles outside the Prezius application,
removing the generic explanatory/color-legend text, and adding the missing
version-changed events. They then explicitly stated:

> no you cand directly make the changes in v1, no new version needed here

This authorizes correcting **v1 outputs**, not changing the approved AKs,
assessment, sources or decisions. The previous Ready result is preserved in
Git commit `20f3f19`, with snapshot SHA-256
`0ba79181b3a17b499d07497418d3508afdb5a605c82724e2085764a9605e221f`.
The helper records that prior fingerprint and the user's authorization.
The untouched automatically opened v2 review was canceled; no v2 is produced.

- PAMS profile marker **14** is retained, but its artifact is outside both the
  Prezius parent hierarchy and the application's geometric boundary.
- The entire generic "Principal integrations only" / color-key note is
  removed, without replacing it with another explanatory canvas annotation.
- Every changed event in the already-approved row 13 is shown, including the
  four named omissions and the also-omitted ApplicationCreated and draft
  required-documents-changed contracts. These are existing scope, not new
  event types or newly introduced feature behavior.
- `PreziusRegistrationDocumentOutdatedEvent` is the canonical spelling in the
  approved source; the user's `PreziusRegistratonDocumentOutdatedEvent`
  spelling refers to that existing contract.
- Existing change IDs **1-16**, all business descriptions, role assignments,
  flag coverage and attachment identity/revision metadata remain unchanged.

### Complete changed-event inventory

Established before correcting the drawing; each entry is an existing,
changed/orange event with marker **13**.

| Canonical event | Target version in approved scope | Producer | Principal consumer shown |
|---|---|---|---|
| PreziusApplicationCreatedEvent | 1.5.0, after mandatory-office 1.4.0 stage | Application | Input |
| PreziusApplicationSubmittedEvent | 1.1.0 | Application | Input |
| PreziusApplicationAcceptedEvent | 1.3.0 | Application | Audit, Billing, Input |
| PreziusApplicationDeletedEvent | 1.1.0 | Application | Input |
| PreziusApplicationDocumentsRejectedEvent | 1.3.0 | Application | Input |
| PreziusApplicationReadyForApprovalEvent | 1.1.0 | Application | Input |
| PreziusDraftApplicationRequiredDocumentsChangedEvent | 1.1.0 | Application | Input |
| PreziusRegistrationCreatedEvent | 1.5.0, after mandatory-office 1.4.0 stage | Register | Order |
| PreziusRegistrationUpdatedEvent | 1.3.0 | Register | Order, Document, Autorisaziun Permit |
| PreziusRegistrationDocumentOutdatedEvent | 1.1.0 | Register | Document |

Application Approved remains unchanged gray context. Final validation checks
the actual event identifiers and producer/consumer links, not merely the
presence of marker 13.

## Explicit in-place correction - 2026-11-26

Per user instruction to apply the three-state arrow color rules in `v1`:
- **Orange (`#ff9c51`)**: 25 existing publishing, consuming and REST-calling arrows updated to new event versions or extended REST APIs.
- **Blue (`#518ad6`)**: 5 newly introduced relationships (`prezius-register-ui` calling the new merged `GET /ui-api/registrations/{id}` endpoint, `prezius-application-ui` browser deeplink to `prezius-audit-ui`, and `prezius-order-service` newly consuming `PreziusRegistrationCreatedEvent` / `PreziusRegistrationUpdatedEvent` and calling `GET /public-api/registrations/{registrationId}`).
- **Grey (`#666666`)**: 3 unchanged existing relationships (`prezius-audit-ui` read and `PreziusApplicationApprovedEvent` publish/consume).

