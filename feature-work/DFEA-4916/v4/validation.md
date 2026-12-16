# DFEA-4916 - Architecture approval of v4

**Approved (diagram deferred)**, not a fully validated Ready bundle or Confluence publication.

Recorded: 2026-12-16T16:01:45+01:00

Approval: User 2026-12-16 explicitly requested these current-v4 output corrections: mirror the previously agreed #3A/#9A deletion of legacy-AUDIT reconciliation wording in changed-sections.md and documentation-updates.md, and remove the entire Open technical architecture points, Resolved business clarification and documentation, and Acceptance-criteria mapping sections from the HTML and mirrors. The user confirmed no existing AUDIT invoices. Whole-file verification permits only those two bullet replacements and the requested detail-section deletions; all other HTML bytes, four macros, review markers, approved inputs/decisions and previous versions remain unchanged. All 11 mirrored HTML blocks, documentation updates, preservation records, scoped whitespace checks, HTML validation and 74 tests pass. Re-approve the same v4 under the existing explicit diagram deferral; no new version, draw.io, PNG, application change, publication, commit or personal deployment.

## HTML validation

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v4/DFEA-4916-architecture.html: 1 tables, 11 numbered change rows, 4 macros (code, drawio)
OK - no findings
```

Diagram, marker synchronization and preview validation remain explicitly deferred. No draw.io source or PNG is generated, copied or changed by this operation.

Retained source: `v3/DFEA-4916-architecture.drawio` (SHA-256 `e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96`).

## Earlier validation records

# DFEA-4916 - Output-only correction validation of v4

The user explicitly requested this same-version output correction on
2026-12-16. Remove the unnecessary legacy-AUDIT wording in #3A/#9A and the
three standalone technical/business/AK-mapping detail sections. The exact
current HTML and documentation/copy-ready mirrors are verified; all approved
inputs, decisions, previous versions and diagrams are unchanged.

```text
validate_confluence_html.py v4/DFEA-4916-architecture.html
1 tables, 11 numbered change rows, 4 macros (code, drawio)
OK - no findings

python3 -B scripts/run_tests.py
Ran 74 tests
OK
```

Previous approved-v4 HTML SHA-256:
`5cf8c2298f3d9f7ac998ceb8644702789022c3d8c1dc59c0babcced008d465f1`.
Corrected HTML SHA-256:
`f9d3c956af4cfc8100da6b86c2cc2be4eda8c7b4bf71f305b4eed53145bd8509`.

The whole-file comparison allows only the two exact bullet replacements and
the requested three-section deletion. All other HTML bytes, four macros and
review markers are identical to the initially approved v4. No numbered FA
point is added or removed; the unchanged 28 lettered sections and seven
complete rows are still verbatim against approved v3.

All 11 remaining HTML fences in changed-sections.md match current HTML,
ignoring only blank-line indentation as previously documented. Obsolete
replacement fences are removed and their whole-section deletion instructions
are mirrored in both Markdown outputs. B20's numbered rules, APPLICATION
compatibility and normal release validation are preserved.

Approved-input fingerprint remains:
`f211b2a25fb7a684ce598d1c92be8e9b55647864fc11581f85517409e6f8dcd7`.
The original assessment/source/decision snapshots are intentionally immutable;
this correction updates the requested outputs only.

The helper now supports explicitly authorized output-only correction and
re-approval of an Approved diagram-deferred version. Focused tests verify
same-version history, both snapshot hashes, unchanged inputs/diagrams and
rejection of input/decision changes. A Ready correction still cannot bypass
its full Ready-validation gate. No new diagram or preview is generated.

## Previous approval and validation records

# DFEA-4916 - Architecture approval of v4

**Approved (diagram deferred)**, not a fully validated Ready bundle or Confluence publication.

Recorded: 2026-12-16T14:20:59+01:00

Approval: User on 2026-12-16 explicitly requested v4 after the B20 scope discussion and confirmed v4_outputs=html-and-documents, audit_context=persist-legal-basis and agreement_options=hallmarking-only. The approved architecture is represented by the updated HTML and documents: MA selects the audit rubric in the existing cost dialog before release; EMKG four choices, GWG BANK_TRADE_FEES only, AGREEMENT HALLMARKING only. Exact checks verify six changed subsections, four parent roll-ups and 35 verbatim FA points with compatible APPLICATION inputs. No new draw.io or PNG is generated or copied; retain the existing source reference and explicit diagram/preview deferral, not a fully validated Ready bundle or publication. Earlier snapshots remain protected; the existing no-commit/no-deployment boundary is retained.

## HTML validation

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v4/DFEA-4916-architecture.html: 2 tables, 11 numbered change rows, 4 macros (code, drawio)
OK - no findings
```

Diagram, marker synchronization and preview validation remain explicitly deferred. No draw.io source or PNG is generated, copied or changed by this operation.

Retained source: `v3/DFEA-4916-architecture.drawio` (SHA-256 `e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96`).

## Earlier validation records

# DFEA-4916 - Validation of v4

HTML, OpenAPI and exact-preservation checks pass. Diagram and preview
validation are explicitly deferred; this does not claim a fully synchronized
Ready bundle or Confluence publication.

## Architecture HTML

```text
validate_confluence_html.py v4/DFEA-4916-architecture.html
2 tables, 11 numbered change rows, 4 macros (code, drawio)
OK - no findings
```

Current HTML SHA-256:
`5cf8c2298f3d9f7ac998ceb8644702789022c3d8c1dc59c0babcced008d465f1`.
Approved-v3 HTML SHA-256:
`51cc65e081034662c9cebfda6c98b7b1536d6fd333ed3595dcc093454c0063de`.

## OpenAPI contract checks

The existing YAML parser successfully loads the two path fragments.
The AUDIT input contains all five existing FeeRubric values; invoiceVersion,
updatedPositions and the existing positionId/costNoVat requirements remain.
APPLICATION omits the AUDIT-only field, keeping its cost-update input
compatible. The release body still requires invoiceVersion only and its
description includes the saved-rubric/context guard.

These are specification checks, not application implementation or HTTP tests.

## Exact FA and raw-byte preservation

[preservation.json](preservation.json) inventories all 45 numbered/lettered
points and records their original/current raw hashes:

- Six changed lettered sections: #3A, #3C, #3D, #4B, #5A, #9A.
- Four changed parent descriptions: #3, #4, #5, #9.
- All 28 other lettered sections and seven complete rows are verbatim.
- No point is added or removed; component/feature-flag metadata is unchanged.
- Every HTML byte outside the section and non-numbered allowlists is preserved.
- All review markers and review UUID identifiers remain exact; 34 unchanged
  review-UUID blocks were separately compared byte-for-byte.
- The draw.io and two audit-event macros are byte-identical. The #3C code
  macro changes its body only; its identifier and parameters are unchanged.

[changed-sections.md](changed-sections.md) is generated from actual raw
current-HTML blocks, including the affected scope/OpenAPI/B20/AK-reference
blocks, not independently rewritten summaries.
Only outer blank-line indentation and an extra EOF blank line are removed
from its Markdown fences; every nonempty HTML/code line stays exact.

## Workflow tests and previous snapshots

```text
python3 -B scripts/run_tests.py
Ran 70 tests
OK
```

Tests cover explicit diagram-deferred approval, absent/newly omitted preview
artifacts, changed-input and invalid-HTML/pending-record rejection, immutable
Approved snapshots and preserved normal Ready/correction validation.
All previous Ready/Approved snapshots match their protected hashes:

| Version | Protected snapshot SHA-256 |
|---|---|
| v1 | bb23f62fb53d897892f9f3e663872a709afd41de398a75e01252c37b04ca71b6 |
| v2 | dfe103729d314651188141b37d729c612a175d6f630dfdd243472d58f0b054a7 |
| v3 | 47343dd12788944e6bec368f45e4d157e841a84a99bdafa6fc32f03c55e5d588 |

The user-authorized v3 cached-input restoration exactly reproduced its
original recorded input fingerprint before approval. V3 architecture
HTML/draw.io/PNG outputs were not changed.

## Sources and deferred diagram

The saved feature page is byte-identical to the cached revision 141.
The manifest records only that page as current text; linked snapshots and
attachment revisions remain inherited and the capture is partial. AK5.6's
form URLs are supplied, not missing; Figma remains unavailable without
reopening the agreed dialog choice. The v4 assessment compares all changed AKs
and keeps unrelated FA content outside this B20 delta.

No v4 architecture.drawio or architecture.png exists. No new diagram/export
HTML, PNG, renderer report or fabricated attachment revision is produced.
The existing draw.io macro retains its original metadata and references.
The retained v3 source still depicts the old lookup/#10; its PNG is empty.
Neither is represented as a current validated v4 drawing.
The feature's existing no-commit/no-deployment boundary is retained; no
staging, commit, publication or personal-skill deployment is performed.

| Retained v3 artifact | SHA-256 |
|---|---|
| Draw.io | e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96 |
| PNG (empty, unchanged) | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
