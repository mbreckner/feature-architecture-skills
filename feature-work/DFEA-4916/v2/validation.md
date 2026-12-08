# DFEA-4916 - Validation of v2

Reviewed: 2026-12-08T17:57:43+01:00

## Automated checks

### validate_confluence_html.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v2/DFEA-4916-architecture.html: 3 tables, 12 numbered change rows, 4 macros (code, drawio)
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

Renderer: Actual local mxGraph 4.2.2 with official draw.io Shapes.js/mxArrows.js/flowchart stencils, explicit rect alias and draw.io black-text defaults, Google Chrome via playwright-core; network blocked during rendering; source hash verified against v2/rendering.json.

Viewed the regenerated 2362 x 1301 PNG and compared it with the bundled DFEA-3319 reference. Verified neutral canvas, dashed service groups, separate compact backend/UI boxes, outlined database/person glyphs, black readable text, correct new/changed/existing colors and seven new/version-changed events. The audit invoice-event arrows are removed, the blue billing lookup terminates on its provider API circle, and the application backlink is visible. Feature-flag ribbons are on audit-ui and billing-service; external PAMS marker 10 and the required document consumer marker 11 are clear, with routes outside unrelated component interiors. All 12 distinct markers match the HTML. Current XML SHA-256 e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96 matches the renderer report; all cells/stencils rendered without errors. Measured bounds 2321.5 x 1261 are represented by macro dimensions 2322 x 1261; actual published attachment name/revision are preserved, not inferred from local v2. The accepted fee-rubric business question remains open and blocks automatic billing per unresolved basis. Workspace 31 tests and eight embedded OpenAPI request-schema cases passed; no application implementation or Confluence publication is claimed.

Draw.io SHA-256: `e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96`

PNG SHA-256: `935e400af52b309eb9b4fa62397a71ab9f56ab140b60d46c855780b50c6cd3b2`

The renderer and inspection notes are a manual attestation, not an automated visual check.
