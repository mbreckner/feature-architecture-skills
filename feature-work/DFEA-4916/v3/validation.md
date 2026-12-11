# DFEA-4916 - Validation of v3

The requested HTML delta is complete and validated. The version remains
**Draft** because the user explicitly deferred diagram regeneration: the
retained drawing is structurally valid but still depicts the superseded
billing lookup. No fully diagram-synchronized Ready status or new rendering
is claimed.

## Existing artifact validators

All three commands completed with exit code 0 and no warnings/findings:

```text
validate_confluence_html.py v3/DFEA-4916-architecture.html
2 tables, 12 numbered change rows, 4 macros (code, drawio)
OK - no findings

validate_drawio.py v3/DFEA-4916-architecture.drawio
63 vertices, 30 edges, 19 change markers
OK - no findings

check_markers.py v3/DFEA-4916-architecture.drawio v3/DFEA-4916-architecture.html
diagram markers (19 cells, 12 distinct): 1, 10, 11, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
table rows      (12 rows, 12 distinct): 1, 10, 11, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
OK - markers and table rows match
```

These are structural checks, not proof of semantic agreement with the retained
diagram. The mechanical collector ran them read-only; the coordinator read
the raw output and recorded it here.

## Exact text preservation

[preservation.json](preservation.json) records the current/baseline HTML
hashes and the complete section comparison. Raw markup blocks, not merely
normalized text, were compared.

- Exactly nine changed lettered sections and two removed sections; no additions.
- All 26 other lettered sections and five complete rows are verbatim.
- All four structured macros, architect review markers, separate feature-flag
  footer, original scope note and attachment metadata remain exact.
- Only the three approved component-scope labels and the affected dependency,
  technical-preparation and AK-reference blocks change outside the subsections.
- A separate visible note identifies the retained diagram as deferred.
- [changed-sections.md](changed-sections.md) is generated from the actual current
  HTML blocks, not independently reworded summaries.
- #3E and its #9B rollout reference were simplified in plain language at the
  user's request; cancellation behavior and scope are unchanged.

Current HTML SHA-256:
`d3d867ce3aa3f8338410f77c21a9a3a5ee89d8ccdfe493bcf48164a711cfb6cf`.
Registered edited-v2 HTML SHA-256:
`5504c30f65a589c9a62e599b17083b563ddca7040502652850977688991bb456`.

## Workflow and source integrity

The authorized guarded-adoption helper and existing workspace behavior passed
`python3 -B scripts/run_tests.py`: **64 tests passed**. Tests cover both feature
layouts, explicit authorization, exact/stale hashes, unchanged approved inputs,
older Ready protection, retained output bytes and correction history. Normal
validation still applies after adoption.

The coordinator also verified:

- Ready v1 snapshot remains
  `bb23f62fb53d897892f9f3e663872a709afd41de398a75e01252c37b04ca71b6`.
- Registered Ready v2 remains
  `dfe103729d314651188141b37d729c612a175d6f630dfdd243472d58f0b054a7`.
- V3 approved assessment/source/decision fingerprints match the recorded
  approval; root decisions and the version snapshot are identical.
- All 38 inherited pages and 117 attachment references resolve locally; page,
  attachment and missing-resource entries are unchanged. Manifest status
  honestly remains partial, without a new live Confluence capture.
- Scoped `git diff --check` passes. No application repository was modified.

## Retained diagram provenance

V3 XML, PNG and rendering.json are byte-identical to registered v2. The actual
local mxGraph rendering report still matches that XML; no new renderer was run.

| Artifact | SHA-256 |
|---|---|
| Draw.io | `e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96` |
| PNG | `935e400af52b309eb9b4fa62397a71ab9f56ab140b60d46c855780b50c6cd3b2` |
| rendering.json | `3badace8ed15e61f2831109628a52bd08a4b755fc9b4ad99ebe232fe62eb897c` |

The previous preview was viewed during v2 baseline registration. It is not
presented as a newly reviewed or updated v3 architecture drawing. No attachment
revision, diagram bounds or macro identifiers were fabricated or changed.
