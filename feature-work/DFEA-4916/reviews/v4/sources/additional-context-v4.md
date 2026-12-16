# DFEA-4916 - Additional user context for v4

Date: 2026-12-16. These are current decisions, not inferred acceptance criteria.

## B20

The user clarified that the employee must specify the fee rubric in the same
dialog used to edit costs, before releasing the invoice. AK6.8 defines the
relevant material numbers: four options for EMKG and one for GWG. This resolves
the prior per-basis mapping deferral; it does not authorize automatic selection
from an application fee or a business partner's licence.

## Explicit version request and confirmations

User request: "make v3 approved, not draft anymore. And create a v4. But I think
the drawio source stays unchanged right? If thats the case, do not create new
drawio html and png"

The subsequent confirmation selected:

- v3_status = approved-diagram-deferred: record approval of the v3 architecture
  with diagram validation deferred, using explicit workflow support; do not
  claim fully validated Ready.
- v4_outputs = html-and-documents: updated architecture description HTML and
  change documents only; no new draw.io or PNG.
- audit_context = persist-legal-basis: retain legalBasis from the existing
  audit-created event in AuditBilling.
- agreement_options = hallmarking-only: legalBasis AGREEMENT offers only
  HALLMARKING, material number 531000409, not all four EMKG choices.

The user separately confirmed restore_original_v3_inputs = true, authorizing
restoration of original cached PNG/XLSX inputs from v2 into reviews/v3/sources
and v3/sources. The repaired snapshot and review each match the original v3
input hash c8d17a224ea56660c7eb3e48433756a5647358f162eefb90458efd2084741535.
Architecture HTML, draw.io source and preview PNG outputs stay unchanged.

## Continued boundaries

V4 changes B20 and its directly dependent domain, draft API, dialog and release
descriptions only. Unaffected FA sections remain verbatim. No application code,
Confluence publication, Kafka registry change or personal-skill deployment is
requested. Existing diagram synchronization remains deferred; the B20 change
adds no component or integration requiring a new drawing.
