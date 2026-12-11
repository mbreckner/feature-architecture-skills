# DFEA-4758 - Decisions

| ID | Kind | AKs | Topic | Decision/status | Rationale | User confirmation/date |
|---|---|---|---|---|---|---|
| D4 | Architecture | AK2.6, AK2.6.A, AK3.3, AK3.4 | Reuse the application lifecycle and add final approval evidence | Recorded baseline: agreement new registrations and renewals use FULL; deletion uses the existing deletion flow. Audit status starts PENDING. Submission requires application form and proofs; APPROVAL requires no documents; FINAL_APPROVAL requires the final contract. Approval additionally retains the existing non-pending-audit guard. Reuse customer-action completion for system advancement when no customer documents are due. | Row 2 extends existing lifecycle mechanisms rather than defining a separate agreement workflow. Empty document gates remain fulfilled, preserving marks/licences. Audit/billing orchestration supplied by other features is not implicitly completed. | Published page revision 349, row 2; assessment approved 2026-11-25. |
| D6 | Architecture | AK1.1, AK3.6, AK4.8 | Register lifecycle and a common registration-details API | Recorded baseline: use three-year agreement validity and the existing registration lifecycle/notifications. Merge the separate mark/licence detail reads into a registration read with required `type` discriminator, variant-specific `oneOf` responses, and `registrationDetailType`; add office and agreement action eligibility. Keep separate UI detail components. | Row 4 explicitly avoids a third parallel detail endpoint while retaining typed responses and existing mark/licence eligibility. The user confirmed the minimal UI caller adaptation in D16. | Published page revisions 349/352, row 4; assessment approved 2026-11-25. |
| D7 | Architecture | AK1.0, AK2.2, AK3.3, AK4.8 | Evolve existing Kafka contracts in controlled stages | Recorded baseline: extend existing event types rather than add standalone agreement-state events. Add mandatory office data to the specified business-partner references; extend agreement enums and the ready-for-approval event with optional `editableDocumentTypes`. Use the source's FORWARD mandatory-field stage and BACKWARD enum-extension stage, with their different rollout ordering. | Row 13 explicitly chooses these payload changes. They are a feature-specific exception to an identifiers-only event design; do not silently replace them with REST lookups. Exact event versions and consumers are recorded below. | Published page revision 349, rows 2, 5, 7-8, 10-13; assessment approved 2026-11-25. |
| D8 | Architecture | AK1.1, AK2.11, AK3.3, AK3.4 | Input owns document locking and editable-contract preparation | Recorded baseline: on ready-for-approval, lock the context and create/unlock the event's editable document types. Reuse context ownership metadata from an existing document, rather than accepting replacement owner/office values. Use office information from the specified events instead of a fixed ZEMK default. Add the contract document permission. | Row 8 and the linked lock-and-add use case preserve Input as document-lifecycle owner. Agreement UI text/type support is limited to row 9; no additional UI flag is implied. | Published page revision 349, rows 8-9; assessment approved 2026-11-25. |
| D9 | Architecture | AK1.0, AK4.8 | Register is authoritative; Order maintains an agreement projection | Recorded baseline: Order consumes registration-created/updated notifications, fetches Register details and maintains `AgreementReference`. Replace only the contract-list source behind the existing port, retaining configuration when the flag is off. Preinspection and certified-material agreements enable material eligibility; domicile agreements enable client-location eligibility. Certificate checks require the certified-material agreement, not merely preinspection. | Row 11 and the linked synchronization diagram distinguish a local read model from the authoritative Register. Existing callers of the contracts port need no separate redesign. Remove only the two contract properties after flag contraction. | Published page revision 349, row 11; assessment approved 2026-11-25. |
| D10 | Architecture | AK4.3, AK4.8.A | Temporary, atomic migration through a DevOps import | Recorded baseline: import the 49 type-one and 9 type-two configured agreements through a temporary DevOps API. Default to dry-run without IDs, writes or events. Execution revalidates and atomically persists registrations, legacy-synchronization history and created-event outbox entries; reject the whole request on validation/conflict. Imported agreements have no originating application or new-registration customer notification. Generate IDs in Register; remove the import capability after successful production execution. Read office from column BCMP, partner identity from ID Portal PROD, original registration/start dates from EINTRAG, and expiry from VERFALL. | Row 4F's prose and OpenAPI explicitly distinguish migration from application approval. There is no import-level idempotency; an uncertain commit outcome requires checking persisted records before retry. The user clarified that the mapping refers to spreadsheet column values, not literal field values. | Published page revisions 349/352, row 4F; B2 confirmed by the user on 2026-11-25; overall assessment approved 2026-11-25. |
| D12 | Architecture | AK1.5, AK2.5 | Resolve an audit deeplink by application identity | Recorded baseline: Application UI links to Audit UI with `applicationId`; Audit UI resolves the audit-case identity and shows an explicit not-yet-created message if necessary. Do not introduce an audit-created event or application-side audit-ID projection for this link. | Rows 3 and 6 deliberately use application identity across the asynchronous creation boundary. Broader lookup authorization and audit timing remain dependency work, not new decisions here. | Published page revision 349, rows 3 and 6; assessment approved 2026-11-25. |
| D17 | Architecture | AK2.2 | Local EMK-group projection and office selection | Agreed: persist `ControlOfficeGroup` in Application, return the authorized GP's own group through the existing StartOptions response, filter the OpenAPI office enum in the UI and validate the selected office in the backend. Keep the employee-only BusinessPartner list unchanged. | Alternative: a new GP-filtered ControlOffice endpoint or an authorized-partner list. Reusing the existing GP read avoids another API and partner-list exposure; backend validation handles stale UI data. | User selected `ui-filter-backend-validation` and `start-options-response` on 2026-12-10; approved plan execution and next local v2. |
| D18 | Architecture | AK3.3, AK3.4 | Approved contract snapshot on the registration | Agreed: copy `APPLICATION_CONTRACT` from `REGISTRATION_APPLICATION` to `REGISTRATION` on application-based creation/renewal. Keep originals, previous snapshots and intern/extern classification; publish only external copies in the registration's Output dossier group. | Alternative: reference the originating application context. Copies cost storage but preserve registration navigation and isolate approved evidence; retain provenance and stable identities for retries/late events. No enlarged registration-event payload or new publication pipeline. | User selected `copy-snapshot` and `preserve-internal-external` on 2026-12-10; approved plan execution and next local v2. |

## Evidence and interpretation

Current source: [DFEA-4758](initial/sources/feature-page-revisions/352/published-architecture.txt),
page revision 352, captured on 2026-11-25. The original revision 349 snapshot
is preserved in `initial/sources/`. "Recorded baseline" means explicitly described
on the user's feature page. It does not assert that the choice is implemented,
newly approved in this workflow, or that its original deliberation is known.
Where no historical rationale was documented, the ledger says so or records
only the observable consequence; rejected alternatives are not fabricated.

### D7 - Contract versions and deployment consequences

- Mandatory `controlOffice`: application-created 1.4.0,
  draft-required-documents-changed 1.1.0, registration-created 1.4.0;
  source compatibility mode FORWARD.
- Agreement enum: application-created 1.5.0, submitted 1.1.0, accepted 1.3.0,
  deleted 1.1.0, documents-rejected 1.3.0, ready-for-approval 1.1.0;
  registration-created 1.5.0, updated 1.3.0, document-outdated 1.1.0;
  source compatibility mode BACKWARD.
- Ready-for-approval 1.1.0 additionally carries optional
  `editableDocumentTypes`, derived from FINAL_APPROVAL requirements.
- Do not collapse the mandatory-field and enum stages into one generic
  "consumer first" instruction. The source requires producers to traverse the
  intermediate mandatory-field versions, while final consumers may target
  the later compatible versions. Preserve registered topics.
- Application, Audit, Billing, Input, Document and Autorisaziun consumer
  adaptations are listed explicitly on the source page; Order's registration
  consumers support its new projection.

## Business clarifications

| ID | AKs | Clarification | Status |
|---|---|---|---|
| B7 | AK2.2 | Use F -> BAZG, N -> NE and other/missing EMK-group codes -> BOTH; retain existing role/onboarding eligibility. | Agreed: user selected `order-compatible-both` on 2026-12-10. |
| B8 | AK3.3, AK3.4 | Preserve intern/extern: EMK reads either registration copy, while GP sees only external contracts in Output. | Agreed: user selected `preserve-internal-external` on 2026-12-10. |

## Amendments

### v2 delta baseline

For v2, the user selected the captured published FA revision 440 as the wording
baseline and approved D17/D18, B7/B8 and next-local-v2 generation. Older revision
352 references above remain historical records, not assertions about the active
FA or current code. Historical IDs D1-D16 remain reserved.

The current published table uses 4a/4b and 7a/7b; old local v1 rows 15/16 are not
silently treated as AK2.2/AK3.4 removals. v1 remains available unchanged. v2 uses
the explicitly selected published numbering, current Register UI scope and
existing FF coverage, with no new release-policy decision.
