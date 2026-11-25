# DFEA-4758 - Initial assessment

Baseline: DFEA-4758 page revision **352**, captured on 2026-11-25.
The original revision 349 capture is preserved. The refresh verifies the
user's B1, B2 and B6 corrections; unchanged diagrams were reused after checking
their actual attachment revisions.
The user's existing architecture is the design input. This review is for a
replacement diagram and a traceable decision record, not a feature redesign.

The existing architecture attachment is revision **2** and uses old markers
such as `1a`/`3a`/`9`; the current component table uses **1-14**. Capture both,
but preserve the current table's identifiers.

## Component overview

| Component | Business-level change | AKs |
|---|---|---|
| 1 - prezius-common | Share the three agreement types and the final-contract document category. | AK1.0, AK3.3, AK4.3 |
| 2 - prezius-application-service | Handle office-aware, unique agreement applications with audit and final-contract approval requirements. | AK1.1, AK1.4, AK1.6, AK2.2, AK2.6, AK3.4 |
| 3 - prezius-application-ui | Provide agreement application entry, office selection, overview information and audit navigation. | AK1.5, AK2.1-AK2.5, AK2.6.B, AK2.8-AK2.9, AK3.1-AK3.2, AK3.5 |
| 4 - prezius-register-service | Maintain office-aware agreements, lifecycle actions and the controlled import of existing contracts. | AK1.1-AK1.3, AK3.6, AK4.3, AK4.8.A |
| 5 - prezius-audit-service | Recognize the new agreement data in its existing application integration. | AK1.0, AK2.6 |
| 6 - prezius-audit-ui | Open an application's audit and explain when it is not yet available. | AK1.5 |
| 7 - prezius-billing-service | Apply the defined agreement fees and payment deadline. | AK2.10 |
| 8 - prezius-input-service | Protect office-aware agreement evidence while making the final contract editable at the correct stage. | AK1.1, AK2.11, AK3.3-AK3.4 |
| 9 - prezius-input-ui | Present agreement-specific document instructions and categories. | AK2.11, AK3.3 |
| 10 - prezius-document-service | Recognize agreement data in existing registration-document processing. | AK1.0, AK3.6 |
| 11 - prezius-order-service | Use registered agreements instead of contract lists for order eligibility and certificate-check decisions. | AK1.0, AK4.8 |
| 12 - autorisaziun-permit-service | Remain compatible with the extended registration information. | AK1.0, AK4.8; integration consequence |
| 13 - Kafka events | Carry the agreed office, agreement-type and editable-document information between existing services. | Supports AK1.0, AK2.2, AK3.3, AK4.8 |
| 14 - PAMS profiles | Assign agreement and contract access according to employee responsibility. | AK1.1.A, AK1.1, AK3.3 |
| 15 - prezius-register-ui (confirmed addition) | Keep existing registration detail views compatible with the unified registration detail read. | AK1.1, AK3.6; required caller compatibility |
| 16 - Release (confirmed addition) | Release only the agreed Application display and Order eligibility changes through the feature flag. | AK2.5, AK3.1, AK4.8 |

## Architecture decisions

### Existing design choices D1-D13

The [decision ledger](../decisions.md) records all material architectural
choices already stated on the feature page: reuse of services and lifecycles,
shared vocabulary, office/tenant ownership, application uniqueness, unified
registration details, event evolution and rollout, document lifecycle
ownership, the Order projection/configuration fallback, atomic legacy import,
fees, identity-based audit navigation and PAMS scope.

**Recommendation:** Preserve those choices. There is no reason to invent
alternative designs or claim to know undocumented historical deliberations.
The ledger distinguishes explicit source choices from inferred consequences
and does not assert that planned work is implemented.

**Decision/status:** Approved as the existing design baseline on 2026-11-25,
when the user explicitly selected `approve-and-generate-v1`. At that approval,
no final diagram or numbered version had yet been created.

### D14 - Release coverage and flag name

**Agreed on 2026-11-25:** Use `DFEA_4758_AGREEMENTS` with the published
coverage: Application UI C/D and Order backend's contract-source/certificate
changes. Add Release as change 16 without renumbering 1-14.

**Trade-off:** Only the interpreting components and sections are gated; this
does not hide all agreement functionality or background processing. The flag
name is confirmed directly by the user and does not depend on DFEA-4916.

### D15 - Authoritative feature scope

**Agreed on 2026-11-25:** "DFEA-4916 can be ignored in this feature".
Use the current DFEA-4758 design, captured at revision 352. The older
DFEA-4916 snapshot is retained only as excluded historical evidence.

**Consequence:** Do not import its UI scope, billing exception, event policy,
release policy or open questions; do not introduce a reconciliation or
activation blocker from that excluded page.

### D16 - Registration UI impact of the merged detail read

**Agreed on 2026-11-25:** Add only the required Register UI caller adaptation
as change 15; use 16 for Release. This makes the changed API's caller impact
explicit without importing wider agreement overview, action or renewal UI
work. No additional feature-flag interpretation is introduced for this
compatibility adaptation.

**Trade-off:** The synchronized architecture table gains a missing caller row,
but existing row IDs 1-14 and the separate registration detail components
remain intact. The overall assessment and v1 generation were explicitly
approved on 2026-11-25.

## Diagram and delivery treatment

- Show the directly involved SCSs once, with separate affected backend/UI
  boxes, unchanged/changed lifecycle colors, providing-side API circles and
  only principal event and REST connections.
- Preserve the current source rows 1-14. Events may repeat marker 13; do not
  copy obsolete `1a`/`3a` numbering from the attachment.
- Keep detailed rules, secondary event consumers and event versions in the
  component table and decision ledger, not inside the diagram.
- Retain the published architecture-cell wording and manual notes. Limit
  HTML changes to diagram synchronization, English FF values, and any
  explicitly approved missing UI/release rows.
- Preserve attachment identity `dfea-4758-architecture` and the actual
  captured macro revision 2. Local v1 does not mean attachment revision 1
  or predict the next published revision.
- Generate native draw.io and an actual locally rendered, visually inspected
  PNG only after approval. Do not publish or edit application/architecture
  repositories.

## Business questions

| ID | AK/page | Question or inconsistency | Impact | Status |
|---|---|---|---|---|
| B1 | AK1.6, AK2.6.B; row 3F | Disable creation when `hasOpenApplication` is true. | Aligns the action with the uniqueness rule. | Resolved by user; source fix verified in revision 352. |
| B2 | AK4.8.A; row 4F | BCMP is a spreadsheet column, not an office enum value. | Read each imported office from that column; retain the clarified dataset mapping. | Resolved by user; source fix verified in revision 352. |
| B3 | AK4.3; row 1; common checkout | Where is the reverse-code helper used? | Only its unit test calls it in searched local sources. Retain the evidence; add no helper-change scope or review question. | Explicitly ignored by the user on 2026-11-25. |
| B4 | DFEA-4916 | Should the overlapping feature affect this design? | No: ignore it for this feature, including its scope and open points. | Resolved by explicit user instruction; D15 agreed. |
| B5 | AK2.1.A, AK2.5; source status table | Earlier observation referred only to existing copy-status and invoice-link checklist comments. | Ignore the observation for this review. Preserve published manual notes without adding requirements or claiming the copy is complete. | Explicitly ignored by the user on 2026-11-25. |
| B6 | AK1.1.A; row 14 | Use `prezius_%NE_@agreement-registration`. | Correct PAMS assignment. | Resolved by user; source fix verified in revision 352. |

No business or architecture review question remains open for the requested
diagram. B1, B2, B4 and B6 are resolved; B3 and B5 are explicitly ignored by
the user. No business-question deferral was inferred. The user explicitly
approved this completed assessment and v1 generation on 2026-11-25 by
selecting `approve-and-generate-v1`.

## Evidence and baseline limitations

The source capture includes all feature-page visible images, native draw.io
attachments and the migration workbook, plus relevant creation, domain,
workflow, document and synchronization pages. DFEA-4916 was originally
captured but is now explicitly excluded by user instruction. Actual page and
attachment revisions and the source refresh history are recorded in the
source manifest.

Only the existing local Common, Application, Register and Order checkouts
were inspected. They were not pulled or switched, and are not assumed to be
the latest master or production. Register has pre-existing staged/worktree
changes, which are preserved. In particular, Order's local commit is from
February 2026: it proves the inspected configuration adapter exists, not the
absence of later implementation.

The B3 usage search additionally covered local Java, Kotlin, Groovy and Scala
sources and found only `AgreementTypeTest.java:17`. The common checkout remains
clean at its recorded commit. This does not prove the absence of consumers
outside the workspace or on newer, unfetched revisions.

The linked synchronization source diagram still labels its owning box as
Application while its page and feature scope assign the new projection to
Order. Record that documentation update; do not copy the stale box label
into the architecture diagram.
