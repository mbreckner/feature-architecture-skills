# DFEA-4916 - Validation of v2

Reviewed: 2026-12-10T12:36:46+01:00

## Automated checks

### validate_confluence_html.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v2/DFEA-4916-architecture.html: 2 tables, 12 numbered change rows, 4 macros (code, drawio)
OK - no findings
```

### validate_drawio.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v2/DFEA-4916-architecture.drawio: 63 vertices, 30 edges, 19 change markers
OK - no findings
```

### check_markers.py

```text
diagram markers (19 cells, 12 distinct): 1, 10, 11, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
table rows      (12 rows, 12 distinct): 1, 10, 11, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
OK - markers and table rows match
```

## Recorded visual review

Renderer: Preserved actual local mxGraph 4.2.2 rendering from v2; source, PNG and rendering.json hashes verified unchanged. No new rendering.

2026-12-10: Viewed the unchanged PNG again for the authorized v2 baseline registration. Original layout, all 12 component markers, lookup integration, seven new/version-changed events and real attachment metadata remain as recorded. Current edited v2 HTML is the architect-selected baseline, with only two explicitly approved stray opening p tags removed before #3E and #6B. Raw-byte comparison against the saved current-v2.html verifies no wording, heading, link or review-marker changes. Helper safeguards passed all 64 workspace tests. Approved inputs and older version remain unchanged. This registers v2 only; v3 will replace lookup with milestone projection. No commit, deployment or publication.

Draw.io SHA-256: `e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96`

PNG SHA-256: `935e400af52b309eb9b4fa62397a71ab9f56ab140b60d46c855780b50c6cd3b2`

The renderer and inspection notes are a manual attestation, not an automated visual check.
