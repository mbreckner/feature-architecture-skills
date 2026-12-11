# DFEA-4758 - AK2.2 and AK3.4 delta implementation plan

## FA execution status

The user requested architecture-version generation and selected
`create-next-v2` after confirming that the local history has only v1.
Create FA v2 against the captured published revision 440, preserving v1
and all unaffected wording. Deliver the architecture HTML, matching
draw.io/PNG, exact changed/unchanged section history and a partial-update guide.

This execution does not implement the application repositories. The original
implementation work packages below remain pending; FA execution is tracked
separately in SQL under `fa-v2-*`.

## Problem and approach

AK2.2 requires agreement-office selection to respect the business partner's
Datahub EMK group. AK3.4 requires the approved contract to be accessible through
the agreement registration: EMK uses Input; the business partner uses Chartera
Output.

Implement only these deltas against the published FA at page revision **440**.
Reuse existing synchronization, application creation, document contexts and
publication mechanisms. Preserve all unrelated FA sections and still-accurate
paragraphs verbatim. This is a planning artifact, not authorization to implement,
edit an FA, generate a numbered version or publish.

## Confirmed decisions

| Topic | Agreed direction |
|---|---|
| Feature identity | DFEA-4758 is correct; DFEA-3578 in the original request was a mistake. |
| Office selection | Persist `controlOfficeGroup` locally; filter the existing OpenAPI office enum in the UI and validate the selected office in the backend. No ControlOffice endpoint. |
| GP metadata API | Add the GP's own group to the existing `GET /ui-api/application-start-options` response. Keep the employee-only BusinessPartner list unchanged. |
| Mapping/default | Reuse Order's mapping: `F -> BAZG`, `N -> NE`, other or missing group values `-> BOTH`. This fallback is explicitly agreed, not an implicit fail-open assumption. Existing EMK-role/onboarding eligibility remains unchanged. |
| Contract storage | Copy the approved contract-document snapshot into `REGISTRATION`. Retain the application original and previous registration contract snapshots. |
| Copy triggers | Agreement registrations with an application reference: `PreziusRegistrationCreatedEvent`; `PreziusRegistrationUpdatedEvent` only when `changeType=RENEWAL`. |
| Classification | Preserve `intern/extern`. EMK can read the registration copy in either case; GP sees only externally classified files in Chartera Output. Do not force all final contracts to become external. |

The alternative office design was a new GP-filtered ControlOffice endpoint.
It would centralize filtering but is neither implemented in the inspected
Application checkout nor planned in the published FA. FA #3E explicitly obtains
the office values from the OpenAPI enum.

The alternative contract design was a reference/deeplink to the originating
application context. It avoids duplicate file storage but requires cross-context
authorization and renewal-source resolution. The agreed copy preserves the
existing registration-context navigation and isolates the approved snapshot.

## Verified current state

- Application currently persists `BusinessPartner`, not a class named
  `OnboardedBusinessPartner`. It has no group field; the Datahub role DTO contains
  only `businessId`. Add the field to the actual onboarded-GP projection without
  introducing an unrelated entity rename or hierarchy.
- Single/all-partner synchronization and Datahub-created/updated adapters
  already exist. Order has a service-local `ControlOfficeGroup` enum and EMK-role
  mapping. Do not introduce an Application-to-Order service dependency or move
  Order's enum as part of this delta.
- `GET /ui-api/businesspartners` currently checks employee permissions. The GP
  already loads `GET /ui-api/application-start-options`, whose response contains
  `startOptions` and whose GP ID is derived from existing authorization.
- `ControlOffice.tenant` provides the backend classification. The agreed office
  list is the eight enum values excluding `BAZG` and `ZEMK`: seven BAZG offices,
  including `BASC`, and `CDFC` for NE. Do not substitute
  `canDoContractProcess`: that existing flag excludes BASC and includes ZEMK,
  contrary to this feature's list.
- Input's registration-created consumer currently creates only
  `ADDITIONAL_REGISTRATION_DOCUMENTS`. There is no registration-updated
  consumer or context-copy use case. Existing ports support context/document
  creation and file download/upload.
- An Input `File` belongs to one `Document`; reassigning it would move the
  original, not create a second-context snapshot. The current file model does
  not persist `publishForBusinessPartner`, although upload emits that flag.
- Confirming an application context archives/locks it while retaining download
  access. Do not confirm the whole registration context: it must remain usable
  for subsequent renewals and additional registration documents.
- Input's registration resolver/view currently requests and displays only
  `ADDITIONAL_REGISTRATION_DOCUMENTS`; its return navigation supports only
  MARK and LICENCE. A backend copy alone would therefore not make the contract
  visible in that UI.
- Register already distinguishes employee document management in Input from GP
  retrieval in Output. Its Output dossier-group deeplink uses
  `Registration.businessId`.
- The inspected Document checkout publishes uploaded invoices/test reports,
  not contracts. The captured publication documentation describes the broader
  generic publication flow, including REGISTRATION lookup. Treat that as
  documented dependency work, not proof that it is implemented in this checkout.

## Exact FA change allowlist

IDs refer to the published table, not obsolete diagram markers or local v1.
For alphanumeric row #4b, `#4b / B` means subsection B of the Register UI row.

| AK | FA point | Required delta only |
|---|---|---|
| AK2.2 | #2a | Add local `controlOfficeGroup` to the onboarded-GP projection, its type and migration/default. Preserve existing Application/RegistrationReference office changes. |
| AK2.2 | #2b | Validate agreement offices against the GP group and existing eligibility/renewal constraints. Preserve mark/licence defaults and other creation rules. |
| AK2.2 | #2f | Add `controlOfficeGroup` to the existing StartOptions response for the authorized GP; extend its query/result accordingly. Do not open the BusinessPartner list. |
| AK2.2 | #2i - new | Describe the Datahub mapping and single/all-partner synchronization/backfill in `SynchronizeBusinessPartnersUseCase`. |
| AK2.2 | #3e | Filter the existing enum-based creation dropdown by the GP group. Keep the exclusion of BAZG/ZEMK and all existing tile texts. |
| AK2.2 | #3f | Apply the GP-group filter in the deeplink modal as an intersection with the existing registration-tenant restriction. Preserve preselection and open-application blocking. |
| AK3.4 | #1b | Allow `APPLICATION_CONTRACT` in both `REGISTRATION_APPLICATION` and `REGISTRATION`; preserve its name, role, codes and other settings. |
| AK3.4 | #8a | Add consumption of the already-planned `PreziusRegistrationUpdatedEvent` 1.3.0 for agreement renewals. |
| AK3.4 | #8d - new | Describe final-contract copying, provenance/classification retention, idempotence, read-only snapshots and the existing registration-event triggers. |
| AK3.4 | #9 - append only | Add contract retrieval/display/download in the registration view, its role checks and AGREEMENT return navigation. Preserve all existing text, including `intern/extern`. |
| AK3.4 | #4b / B | Specify the agreement detail caller/navigation: EMK to Input with registration identity/type; GP to the existing Output dossier group. No new action or detail endpoint. |
| AK3.4 | #10c - new | Reuse/extend `PublishFileForBusinessPartnerUseCase` for external registration contract copies, grouped by `Registration.businessId`. No contract generation or new publication pipeline. |

**Entire rows preserved verbatim:** #4a, #5, #6, #7a, #7b, #11, #12, #13, #14.

**Existing subsections preserved verbatim inside affected rows:** #1a;
#2c, #2d, #2e, #2g, #2h; #3a, #3b, #3c, #3d; #4b / A;
#8b, #8c; #10a, #10b.

Within changed subsections, append or patch only the necessary paragraphs.
Preserve component/FF metadata, headings, ordering, links, markup, review notes
and accurate existing paragraphs. Do not renumber rows or reformat #9 into a
new subsection structure. No wording-only corrections are authorized.

## Planned work packages / todos

All work packages below remain pending; implementation is not started.

| Todo ID | Work package | Scope | Prerequisites |
|---|---|---|---|
| agreements-baseline-readiness | Verifying the implementation baseline | Re-read the intended feature branch and confirm availability of the original FA prerequisites; do not implement the whole feature or automatically pull/switch branches. | None |
| agreements-group-projection | Persisting and synchronizing the GP group | Local enum/field, Datahub role mapping, migration and existing synchronization paths. | agreements-baseline-readiness |
| agreements-group-api | Exposing the authorized GP group | Add the group to StartOptions without changing its existing list or BP-list authorization. | agreements-group-projection |
| agreements-office-validation | Validating agreement offices | Backend group/office validation for agreement creation, preserving existing flow constraints. | agreements-group-projection |
| agreements-office-ui | Filtering agreement office selection | Creation and deeplink modals consume the group; invalidate an out-of-group selection and preserve renewal preselection rules. | agreements-group-api |
| agreements-contract-source | Extending the contract document source | Add REGISTRATION to the existing contract type's supported sources. | agreements-baseline-readiness |
| agreements-contract-copy | Copying approved contract snapshots | Classification/provenance persistence, durable copy/retry handling, existing event adapters and file-upload outbox publication. | agreements-contract-source |
| agreements-contract-views | Showing registration contract documents | Input resolver/view/download/return navigation and Register agreement-document action callers. | agreements-contract-copy |
| agreements-contract-output | Publishing external registration contracts | Existing publication flow, contract-type configuration and registration dossier grouping. | agreements-contract-copy |
| agreements-delta-validation | Validating the complete delta | Focused backend/UI tests, contract compatibility checks, builds/linters and end-to-end GP/EMK navigation. | agreements-group-api, agreements-office-validation, agreements-office-ui, agreements-contract-views, agreements-contract-output |

### Implementation constraints

1. Select the configured EMK role, not an arbitrary Datahub role. Explicitly
   handle null group codes as BOTH: Order's current switch does not itself guard
   a null code. Do not fix unrelated Order behavior. Resynchronize existing
   partners so known NE/BAZG groups are populated rather than remaining at a
   migration default.
2. Backend filtering uses `ControlOffice.tenant`. UI filtering mirrors that
   classification for the existing generated enum and uses the identified GP,
   not the union of all accessible partners or the employee's tenant.
   Loading/API errors are not equivalent to BOTH. Keep existing single-GP
   authorization and require explicit error handling for a missing projection.
3. Copy only the approved `APPLICATION_CONTRACT` document's file set, including
   multiple contract files where present, not all application documents. Keep
   the source file set untouched. Retain origin application/file identity and
   snapshot chronology so delayed older events cannot replace a renewal as
   the current contract snapshot.
4. Use stable target identities and durable copy/provenance state across
   retries. A Kafka idempotence annotation alone does not make external
   Chartera writes atomic with database transactions. Reuse existing context
   creation/locking and download/upload ports; do not move existing File rows.
5. Preserve classification at upload so later copying can reproduce it.
   Recover existing contract classification if such files already exist on
   the intended implementation baseline; do not infer external visibility
   from missing metadata. Keep the target contract snapshot locked/read-only
   without confirming the whole registration context.
6. Agreement events without an originating application, such as imports,
   retain normal registration-context handling but do not manufacture a
   contract. A referenced application with unexpectedly missing contract
   content or a failed remote copy must surface through standard error/retry
   handling, not be acknowledged as a successful copy.
7. Emit the existing file-upload event for completed copies with source
   REGISTRATION, registration correlation ID and the retained publication
   choice. Publish only external files to Output, using the copied file ID as
   source identity and registration business ID for grouping. Obtain required
   registration metadata through the existing public API rather than adding
   contract/owner details to registration events.
8. Keep the existing source-upload `intern/extern` behavior. Ensure the
   external registration snapshot is visible under the dossier group used by
   Register's GP link. Reuse existing publication/notification policy; add no
   bespoke contract rendering or notification flow.
9. Reuse the event versions and fields already present/planned in the FA:
   created application reference, updated application reference/change type,
   file-upload source and publication flag. Align consumer dependencies as
   needed within the new integration scope; do not invent new event versions,
   enlarge payloads or change #13. Preserve existing feature-flag coverage.

## Validation plan

| Area | Focused cases |
|---|---|
| Application mapping/sync | F, N, BOTH/other/null group; matching EMK role; single/all synchronization and later group changes; default/backfill behavior. |
| GP API | Additive StartOptions response; group belongs to the authorized GP; no access to foreign partners and no opening of the employee BP list. |
| Office behavior | BOTH gets eight eligible offices; BAZG gets seven including BASC; NE gets CDFC; BAZG/ZEMK always excluded. Backend rejects a manipulated out-of-group office without persistence/events. Marks/licences retain existing behavior. |
| Application UI | Creation and deeplink filtering, selected-GP changes, invalid preselection, intersection with renewal tenant, and explicit loading/error states. |
| Input copy | Initial creation and renewal; multiple contract files; repeated/concurrent events and partial external failures; stable target identities; delayed creation after renewal; source/original/history preserved; missing source errors; non-renewal/non-agreement/import paths unchanged. |
| Document views | EMK sees/downloads the contract using the existing contract role and correct tenant; contract copies are not editable; additional documents remain unchanged; AGREEMENT return navigation works. |
| Output | Only external copies publish; bytes remain unchanged; internal files are not exposed; grouping matches Register's dossier-group link; publication retry is idempotent. |
| Compatibility | Existing registration/file-upload contracts and API clients handle the required references/source/flag; no new schema fields or unrelated producer/consumer changes. |

Extend the existing mapper, synchronization, creation/start-options,
registration-context, publication and UI test suites. Run the smallest existing
Maven/Jest/Angular selectors that cover the changes, then the affected modules'
builds and existing linters/formatters. No application tests or builds are needed
for this planning-only artifact.

Before any eventual FA update, compare the preserved HTML blocks against the
verbatim published source, not a regenerated or normalized approximation.
Generate no HTML/draw.io/PNG or numbered version until explicitly requested and
approved through the feature-architecture workflow. The existing local v1 is
Draft and must not be overwritten to accommodate changed AKs.

## Manual documentation scope

- Application domain page **1069428283**: BusinessPartner projection/group field
  and type; do not silently rename it to OnboardedBusinessPartner.
- Create Application **987333711**: agreement-office validation in the input
  rules/flow. Determine application start options **982867752**: own-GP group
  result. Document the synchronization delta under the actual Application
  use-case catalog **1107593812**; no direct synchronization-page URL has been
  identified, so do not invent one.
- Common Value Objects **982864901**: APPLICATION_CONTRACT source membership.
  Create context/documents **824685331**: conditional registration contract
  handling while retaining additional registration documents.
- Add the copy use case under Input's actual catalog **803934510**, documenting
  triggers, source/target identity, classification, locking and retries.
  Existing Add documents **1260600134** and Confirm context **1424924407** are
  reused references, not authorization to change their existing behavior.
- Publish file for Business Partner **824687259** and Output overview
  **1362023962**: registration contract publication, external-only visibility,
  copied-file source identity and registration-business-ID grouping.
- Published feature page **1651654809**: only the FA allowlist above. Leave
  other AKs, architecture sections, PAMS, fees, migration and release wording
  unchanged.

## Evidence and limitations

Authoritative source:
https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758+EMK+-+Marken+Bewilligungen+%E2%80%93+Gesuche+f%C3%BCr+Vereinbarungen

Verbatim sources, diagrams and capture metadata:
`files/agreements-plan/sources/manifest.json`.
Verbatim FA block offsets/hashes and the planned allowlist:
`files/agreements-plan/fa-baseline-index.json`.
The feature storage snapshot is
`files/agreements-plan/sources/confluence-1651654809.storage.html`,
revision 440, SHA-256
`4767bf3ebb2706650964d5c0feb53732c6d013e86f859cc3165616402fc7c656`.

| Inspected local repository | Branch | Commit |
|---|---|---|
| prezius-application-scs | master | a6fa5390d4f2672be0ba7f2340be38684d5fe33f |
| prezius-order-scs | master | 101d41fca2c1999514ffaf36a39f6866088ee549 |
| prezius-input-scs | master | 25e5ef1d577cd5badd982092a4bb90442400eac1 |
| prezius-register-scs | fix/prezius-3-0-part-2-coverage | 6a930d043c4619d1ec09a395d324a8f2293c3bd2 |
| prezius-common | master | bb465e641ad8d19304d99b48694a47b9b1df9103 |
| prezius-document-service | master | 4f564e116a7b9a29585cdbebed177d96616d149e |

These are read-only local baselines, not asserted to be latest master or
production. Several original FA changes are not present in these checkouts;
their implementation is a prerequisite, not additional scope for this delta.
Register has two pre-existing untracked package-lock files. The feature-work
repository initially had unrelated modifications; its HEAD advanced from
`a46e40cad54b81bc79957f54c8d61ec0e2c9534a` to
`64e42bc97aec5cb00a1a259c0bc752a82a1bc8b4` during planning. The intervening
changes affect only DFEA-4916's v2 HTML and the feature-work README; DFEA-4758
is unchanged. Do not revert any of those changes.

The manifest is partial because omitted migration material and unrelated
subpages were not fetched. The complete feature AK/FA source, relevant diagrams
and selected use-case pages are captured; those omissions do not block this
two-topic delta plan. No repositories, Confluence pages or existing FA artifacts
are modified as part of planning.
