# DFEA-4758 - Initial assessment

Baseline: DFEA-4758 page revision **349**, captured on 2026-11-25.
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
| 5 - prezius-audit-service | Recognize the new agreement data in its existing application integration. | AK1.0, AK2.6; dependency DFEA-4916 |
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

**Decision/status:** Recorded from the published design; workflow review
approval is still required. No final diagram or numbered version exists.

### D14 - Release coverage and flag name

| Option | Pros | Cons |
|---|---|---|
| A - Keep this page's precise coverage: Application UI C/D and Order backend's contract-source/certificate changes. Confirm whether the flag is `DFEA_4758_AGREEMENTS`. | Preserves the user's architecture; flags are attached only to interpreting components. | Must reconcile the different coverage described on DFEA-4916 before activation. |
| B - Adopt DFEA-4916's broader user-facing flag coverage instead. | Could align the two pages if that is the intended design. | Changes the supplied architecture and moves release markers to other components; cannot be assumed in a diagram-only task. |

**Recommendation:** A. Add one explicit Release row without renumbering 1-14.
The technical flag name originated on the linked page and was subsequently
confirmed by the user for this feature.

**Decision/status:** Option A agreed on 2026-11-25. The user confirmed
`DFEA_4758_AGREEMENTS` and the existing coverage. Release is reserved as
change 16. Overall assessment/version approval is still pending.

### D15 - Source priority and overlapping feature scope

| Option | Pros | Cons |
|---|---|---|
| A - Draw DFEA-4758 revision 349; record DFEA-4916 as dependency evidence and preserve conflicts as open. | Matches the request and avoids importing an older overlapping architecture. | Cross-feature consistency remains an explicit implementation/activation prerequisite. |
| B - Merge and reconcile both architectures now. | Could establish one consolidated design. | Requires new business decisions about billing, audit timing, release, migration and projection scope; exceeds the requested deliverable. |

**Recommendation:** A. Do not copy DFEA-4916's broader UI scope, fee exception,
additional projections or event policy into this diagram.

**Decision/status:** Open; see D15 and B4.

### D16 - Registration UI impact of the merged detail read

| Option | Pros | Cons |
|---|---|---|
| A - Add only the necessary Register UI caller adaptation as new change 15; use 16 for Release. | Makes the changed API's caller impact explicit without redesigning the agreement UI. | Adds one component row missing from the published table. |
| B - Keep Register UI adaptation in DFEA-4916; omit it here and use 15 for Release. | Preserves the exact existing component scope. | Requires an explicit coordinated dependency so removal of old reads cannot break existing clients. |

**Recommendation:** A, limited strictly to consuming the merged registration
detail read. Any wider overview, action or renewal UI work stays in its
agreed feature.

**Decision/status:** Option A agreed on 2026-11-25. Reserve 15 for the minimal
Register UI caller adaptation and 16 for Release. This does not approve any
wider UI work or authorize generation before overall assessment approval.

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
| B1 | AK1.6, AK2.6.B; row 3F | The documented disabled-button condition appears inverted relative to the open-application rule. | UI behavior; does not change diagram topology. | Open; proposed deferral to the feature owner/Application UI team. |
| B2 | AK4.8.A; row 4F | Migration uses BCMP in prose and ZEMK in an example; neither establishes the final import-office policy. | Migration data and validation. | Open; proposed deferral to the migration owner/Register team. |
| B3 | AK4.3; row 1; common checkout | Three identical AH codes conflict with the current first-match reverse-code lookup. | Type identity and compatibility. | Open; proposed deferral to common owners/feature architect. |
| B4 | AK2.6, AK2.10, AK2.14, AK3.7; DFEA-4916 | Dependency architecture overlaps and contradicts this feature, and readiness is not verified. | Blocks declaring end-to-end implementation/activation readiness, not a scoped diagram. | Open; proposed deferral to the DFEA-4916/3319/4727 owners. |
| B5 | AK2.1.A, AK2.5; source status table | Published open comments about tile copy and invoice navigation may be stale. | Detailed UI preparation. | Open; proposed deferral to the feature owner/DFEA-4916. |
| B6 | AK1.1.A; row 14 | The NE agreement-registration grant has a different spelling from the other tenant grants. | Correct PAMS assignment. | Open; proposed deferral to PAMS profile owners. |

These are not silently resolved by generating a diagram. Proposed deferrals
require user acceptance, the owners above, and visible treatment in the
architecture cell/documentation updates. In the first review interaction the
user asked what deferral means and selected `discuss-first`; therefore none
of B1-B6 has been deferred or resolved. D15 and overall assessment/version
approval remain open. No numbered version may be generated yet.

## Evidence and baseline limitations

The source capture includes all feature-page visible images, native draw.io
attachments and the migration workbook, plus relevant creation, domain,
workflow, document and synchronization pages and DFEA-4916. Actual page and
attachment revisions are recorded in the source manifest.

Only the existing local Common, Application, Register and Order checkouts
were inspected. They were not pulled or switched, and are not assumed to be
the latest master or production. Register has pre-existing staged/worktree
changes, which are preserved. In particular, Order's local commit is from
February 2026: it proves the inspected configuration adapter exists, not the
absence of later implementation.

The linked synchronization source diagram still labels its owning box as
Application while its page and feature scope assign the new projection to
Order. Record that documentation update; do not copy the stale box label
into the architecture diagram.
