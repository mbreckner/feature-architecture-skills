# DFEA-4758 - Decisions

| ID | Kind | AKs | Topic | Decision/status | Rationale | User confirmation/date |
|---|---|---|---|---|---|---|
| D1 | Architecture | All | Service boundaries | Recorded baseline: extend the existing services; introduce no microservice. Preserve separate backend and affected UI components. | Explicit in the published architecture introduction. Avoiding a new deployment is a consequence, not a separately documented historical rationale. | Published page revision 349; assessment approved 2026-11-25. |
| D2 | Architecture | AK1.0, AK4.3, AK3.3 | Shared agreement and document vocabulary | Recorded baseline: add `AGREEMENT_MATERIAL_PREINSPECTION`; retain the two existing agreement types; use `AH` as the code for all three; add `APPLICATION_CONTRACT` in common version `v4.13.0`. | Explicit in row 1. One agreement business-ID prefix is required by AK4.3. B3 investigation found only a unit-test caller of the reverse-code helper, not a production dependency in local sources. | Published page revisions 349/352, row 1; assessment approved 2026-11-25. |
| D3 | Architecture | AK1.1.A, AK1.1, AK2.2, AK2.6.B, AK3.1 | Responsible office and tenant ownership | Recorded baseline: persist non-null `controlOffice` on Application, RegistrationReference and Registration; migrate existing records to BAZG. Derive tenant restrictions from office and grants; tenant-unrestricted grants retain cross-tenant access. New agreement applications choose an office other than BAZG/ZEMK; renewals may change office only inside the existing tenant. | Rows 2, 3 and 4 explicitly separate responsible-office selection from tenant authorization. Existing mark/licence applications retain their default. For the legacy import, BCMP names a spreadsheet column, not an enum constant; see B2. | Published page revisions 349/352, rows 2-4; B2 clarified by the user on 2026-11-25; overall assessment approved 2026-11-25. |
| D4 | Architecture | AK2.6, AK2.6.A, AK3.3, AK3.4 | Reuse the application lifecycle and add final approval evidence | Recorded baseline: agreement new registrations and renewals use FULL; deletion uses the existing deletion flow. Audit status starts PENDING. Submission requires application form and proofs; APPROVAL requires no documents; FINAL_APPROVAL requires the final contract. Approval additionally retains the existing non-pending-audit guard. Reuse customer-action completion for system advancement when no customer documents are due. | Row 2 extends existing lifecycle mechanisms rather than defining a separate agreement workflow. Empty document gates remain fulfilled, preserving marks/licences. Audit/billing orchestration supplied by other features is not implicitly completed. | Published page revision 349, row 2; assessment approved 2026-11-25. |
| D5 | Architecture | AK1.4, AK1.6, AK2.6.B | Application and registration uniqueness | Recorded baseline: allow at most one active registration per partner/agreement type; different agreement types may coexist. Block another open new-registration application for a single-registration type. Renewal and deletion applications are mutually exclusive per subject registration. Expose `ALREADY_APPLIED` and `hasOpenApplication`. Disable "Create Application" when `hasOpenApplication` is true. | Row 2 makes start-option presentation and application creation share the same eligibility policy, including the listed non-agreement single-registration types. The user corrected the inverted UI condition; revision 352 verifies the fix. | Published page revisions 349/352, rows 2-3; B1 confirmed by the user on 2026-11-25; overall assessment approved 2026-11-25. |
| D6 | Architecture | AK1.1, AK3.6, AK4.8 | Register lifecycle and a common registration-details API | Recorded baseline: use three-year agreement validity and the existing registration lifecycle/notifications. Merge the separate mark/licence detail reads into a registration read with required `type` discriminator, variant-specific `oneOf` responses, and `registrationDetailType`; add office and agreement action eligibility. Keep separate UI detail components. | Row 4 explicitly avoids a third parallel detail endpoint while retaining typed responses and existing mark/licence eligibility. The user confirmed the minimal UI caller adaptation in D16. | Published page revisions 349/352, row 4; assessment approved 2026-11-25. |
| D7 | Architecture | AK1.0, AK2.2, AK3.3, AK4.8 | Evolve existing Kafka contracts in controlled stages | Recorded baseline: extend existing event types rather than add standalone agreement-state events. Add mandatory office data to the specified business-partner references; extend agreement enums and the ready-for-approval event with optional `editableDocumentTypes`. Use the source's FORWARD mandatory-field stage and BACKWARD enum-extension stage, with their different rollout ordering. | Row 13 explicitly chooses these payload changes. They are a feature-specific exception to an identifiers-only event design; do not silently replace them with REST lookups. Exact event versions and consumers are recorded below. | Published page revision 349, rows 2, 5, 7-8, 10-13; assessment approved 2026-11-25. |
| D8 | Architecture | AK1.1, AK2.11, AK3.3, AK3.4 | Input owns document locking and editable-contract preparation | Recorded baseline: on ready-for-approval, lock the context and create/unlock the event's editable document types. Reuse context ownership metadata from an existing document, rather than accepting replacement owner/office values. Use office information from the specified events instead of a fixed ZEMK default. Add the contract document permission. | Row 8 and the linked lock-and-add use case preserve Input as document-lifecycle owner. Agreement UI text/type support is limited to row 9; no additional UI flag is implied. | Published page revision 349, rows 8-9; assessment approved 2026-11-25. |
| D9 | Architecture | AK1.0, AK4.8 | Register is authoritative; Order maintains an agreement projection | Recorded baseline: Order consumes registration-created/updated notifications, fetches Register details and maintains `AgreementReference`. Replace only the contract-list source behind the existing port, retaining configuration when the flag is off. Preinspection and certified-material agreements enable material eligibility; domicile agreements enable client-location eligibility. Certificate checks require the certified-material agreement, not merely preinspection. | Row 11 and the linked synchronization diagram distinguish a local read model from the authoritative Register. Existing callers of the contracts port need no separate redesign. Remove only the two contract properties after flag contraction. | Published page revision 349, row 11; assessment approved 2026-11-25. |
| D10 | Architecture | AK4.3, AK4.8.A | Temporary, atomic migration through a DevOps import | Recorded baseline: import the 49 type-one and 9 type-two configured agreements through a temporary DevOps API. Default to dry-run without IDs, writes or events. Execution revalidates and atomically persists registrations, legacy-synchronization history and created-event outbox entries; reject the whole request on validation/conflict. Imported agreements have no originating application or new-registration customer notification. Generate IDs in Register; remove the import capability after successful production execution. Read office from column BCMP, partner identity from ID Portal PROD, original registration/start dates from EINTRAG, and expiry from VERFALL. | Row 4F's prose and OpenAPI explicitly distinguish migration from application approval. There is no import-level idempotency; an uncertain commit outcome requires checking persisted records before retry. The user clarified that the mapping refers to spreadsheet column values, not literal field values. | Published page revisions 349/352, row 4F; B2 confirmed by the user on 2026-11-25; overall assessment approved 2026-11-25. |
| D11 | Architecture | AK2.10 | Agreement application fees | Recorded baseline: configure CHF 2,000 for certified material, CHF 250 for domicile hallmarking and CHF 500 for preinspection, using HALLMARKING and a 30-day deadline. Consume the new accepted-event version. | Row 7 supplies concrete fee configuration. Per D15/B4, ignore DFEA-4916 for this feature; do not import its different invoicing statements or create a payment-design blocker from them. | Published page revisions 349/352, row 7; assessment approved 2026-11-25. |
| D12 | Architecture | AK1.5, AK2.5 | Resolve an audit deeplink by application identity | Recorded baseline: Application UI links to Audit UI with `applicationId`; Audit UI resolves the audit-case identity and shows an explicit not-yet-created message if necessary. Do not introduce an audit-created event or application-side audit-ID projection for this link. | Rows 3 and 6 deliberately use application identity across the asynchronous creation boundary. Broader lookup authorization and audit timing remain dependency work, not new decisions here. | Published page revision 349, rows 3 and 6; assessment approved 2026-11-25. |
| D13 | Architecture | AK1.1.A, AK1.1, AK3.3 | PAMS profiles express agreement and contract access | Recorded baseline: remove application roles from the basis profile; scope the expert agreement-application role to BAZG and add agreement-registration/contract roles; add unrestricted agreement-registration/contract roles for Fachadmin; add NE-scoped agreement roles for NE admin, including `prezius_%NE_@agreement-registration`. | Row 14 expresses authorization through existing PAMS profiles and tenant grants, independently of release flags. The user corrected the NE identifier; revision 352 verifies it. | Published page revisions 349/352, row 14; B6 confirmed by the user on 2026-11-25; overall assessment approved 2026-11-25. |
| D14 | Architecture | AK1.0, AK2.5, AK3.1, AK4.8 | Release flag identity and interpreting components | Agreed: use `DFEA_4758_AGREEMENTS`; preserve Application UI C/D and Order backend's contract-source/certificate coverage. Add Release as change 16. Do not import DFEA-4916's broader UI-only policy. | The interpreting component determines marker placement. There is no basis to put flags on Input UI, Audit UI or every backend in this feature. The Release row must explain partial coverage. | 2026-11-25: user selected `preserve-4758-confirm-name`. Included in the overall approval recorded below. |
| D15 | Architecture | All | Authoritative feature scope | Agreed: DFEA-4758, currently captured at revision 352, is authoritative. Ignore DFEA-4916 in this feature. Keep its earlier snapshot only as excluded historical evidence; do not import its scope or treat its open points as this feature's blockers. | Explicit user instruction removes the earlier proposed cross-feature reconciliation. It does not assert implementation readiness or modify other features. | 2026-11-25: "DFEA-4916 can be ignored in this feature". Included in the overall approval recorded below. |
| D16 | Architecture | AK1.1, AK2.6.B, AK3.6 | Registration UI caller changes for the merged details API | Agreed: include only the required Register UI caller adaptation as change 15. Do not import DFEA-4916's wider agreement UI scope. Existing row IDs 1-14 remain unchanged; Release is 16. | Removing/replacing existing UI API endpoints has a caller impact. The published component table contains no Register UI row; the added row makes this necessary compatibility work explicit. | 2026-11-25: user selected `minimal-caller-adaptation`. Included in the overall approval recorded below. |

## Evidence and interpretation

Current source: [DFEA-4758](initial/sources/feature-page-revisions/352/published-architecture.txt),
page revision 352, captured on 2026-11-25. The original revision 349 snapshot
is preserved in `initial/sources/`. "Recorded baseline" means explicitly described
on the user's feature page. It does not assert that the choice is implemented,
newly approved in this workflow, or that its original deliberation is known.
Where no historical rationale was documented, the ledger says so or records
only the observable consequence; rejected alternatives are not fabricated.

The user explicitly requested this decision record on 2026-11-25. Decisions
D1-D13 extract the existing design. D14 and D16 were confirmed in the first
review interaction; D15 was confirmed in the second. B1, B2 and B6 corrections
were verified against revision 352. Overall assessment/version approval is
recorded below.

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

| ID | AK/page | Question | Impact and proposed treatment | Owner/dependency | Status |
|---|---|---|---|---|---|
| B1 | AK1.6, AK2.6.B; row 3F | Which value of `hasOpenApplication` disables application creation? | Corrected to true; no conflict remains between the action and uniqueness rule. | Feature owner / Application UI team | Resolved by user on 2026-11-25; verified in revision 352. |
| B2 | AK4.8.A; row 4F | Does BCMP name an office or a migration spreadsheet column? | It names the column. `controlOffice` comes from each row's BCMP value; other mapping names likewise refer to dataset columns. No BCMP enum is introduced. | Migration owner / Register team | Resolved by user on 2026-11-25; verified in revision 352. |
| B3 | AK4.3; row 1 | Where is `AgreementType.getByCode` used? | Only `AgreementTypeTest.java:17` calls it in the searched local sources; no production caller found. Retain the investigation as evidence, but introduce no helper change or architecture question for this diagram task. | Common owners | Explicitly ignored by the user on 2026-11-25: "Ok can be ignored". |
| B4 | DFEA-4916 | Should the overlapping feature affect this design? | No. Ignore DFEA-4916 in this feature; its snapshot remains excluded historical evidence. Remove the proposed reconciliation/activation blocker derived from that page. | Feature owner | Resolved by explicit user instruction on 2026-11-25; see D15. |
| B5 | AK2.1.A, AK2.5; source status table | What did the earlier observation refer to? | Only existing checklist comments about tile/dialog texts and an invoice-link target. Ignore this observation in the architecture review; do not introduce new requirements or questions. Preserve the published manual comments without asserting that their underlying copy work is complete. | Feature owner / Application UI documentation | Explicitly ignored by the user on 2026-11-25: "Can be ignored as well". |
| B6 | AK1.1.A; row 14 | Which NE agreement-registration role spelling is intended? | Use `prezius_%NE_@agreement-registration`. | PAMS profile owners | Resolved by user on 2026-11-25; verified in revision 352. |

## Amendments

2026-11-25, first review interaction: the user confirmed D14 and D16, asked
"What is documented deferral of B1-B6?", and selected `discuss-first`.
This is not acceptance of any business-question deferral and not approval to
generate a numbered version. B1-B6 remain open with the proposed owners and
impacts above. No previous choices were superseded and no version was created.

2026-11-25, second review interaction: the user reported B1 and B6 fixed,
clarified BCMP as a spreadsheet column for B2, explicitly excluded DFEA-4916
for B4, asked for B3 usage evidence and requested an explanation of B5.
Revision 352 contains the reported source corrections. B3 was investigated
and B5 narrowed as above. D15 supersedes the earlier proposal to retain
DFEA-4916 as a dependency/reconciliation question. No deferral or overall
assessment/version approval was inferred.

2026-11-25, follow-up approval prompt: after receiving the B3 usage result and
the explanation of B5, the user selected `discuss-before-generation`.
Generation remains paused. No new correction, deferral or version approval
was supplied in that response.

2026-11-25, final review-point dispositions: the user stated "B3: Ok can be
ignored" and "B5: Can be ignored as well". B3 and B5 are explicitly ignored
for this architecture review, not left as unresolved decisions or treated as
accepted business-rule inconsistencies. Together with the confirmed B1, B2,
B4 and B6 dispositions, no review question remains open. This statement does
not by itself approve the assessment or request a numbered version.

## Overall assessment and version approval

On 2026-11-25, after all review-point dispositions had been recorded, the
user explicitly selected `approve-and-generate-v1` in the final approval
form: "Approve the completed assessment and decisions; generate v1 draw.io,
rendered PNG and matching documentation".

This approves D1-D16 as the diagram baseline, including the existing
architecture at page revision 352, the confirmed partial feature-flag
coverage, the minimal Register UI caller adaptation, the exclusion of
DFEA-4916, the B1/B2/B6 source corrections and the explicit B3/B5 exclusions.
It supersedes earlier pending-review wording, not the preserved discussion
history. It authorizes local generation and validation, not publication or
application-code changes.
