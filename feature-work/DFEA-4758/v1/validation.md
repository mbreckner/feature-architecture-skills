# DFEA-4758 - Validation of v1

Reviewed: 2026-11-25T16:22:48+01:00

## Automated checks

### validate_confluence_html.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4758/v1/DFEA-4758-architecture.html: 3 tables, 16 numbered change rows, 9 macros (code, drawio, status)
OK - no findings
```

### validate_drawio.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4758/v1/DFEA-4758-architecture.drawio: 74 vertices, 20 edges, 22 change markers
OK - no findings
```

### check_markers.py

```text
diagram markers (22 cells, 16 distinct): 1, 10, 11, 12, 13, 14, 15, 16, 2, 3, 4, 5, 6, 7, 8, 9
table rows      (16 rows, 16 distinct): 1, 10, 11, 12, 13, 14, 15, 16, 2, 3, 4, 5, 6, 7, 8, 9
OK - markers and table rows match
```

## Recorded visual review

Renderer: Local Google Chrome 156.0.8078.47 with mxGraph 4.2.2, official draw.io Shapes.js/mxArrows.js and flowchart database stencils; source/render hashes and readiness checks in rendering.json.

Viewed the final freshly rendered 2021x1671 PNG beside the bundled DFEA-3319 reference. Checked the neutral Prezius canvas, separate external Autorisaziun container, eight dashed service boundaries, compact separate backend/UI components, regular readable labels, outlined person/database glyphs, providing-side API circles, filled orthogonal arrows and correct producer/event/consumer directions. Existing changed elements are orange; the new merged Register UI interface is blue. All 16 table IDs match the 22 yellow markers. Release arrows occur only on Application UI and Order backend, per the approved partial coverage. Removed editor folding controls and kept service-header labels clear; automated routing/overlap checks have no warnings. Every required shape and the actual database stencil were registered, with no missing rendered cells or unknown-shape fallback. The PNG source hash matches the latest XML. HTML bounds are the actual mxGraph 1981x1631, not screenshot padding; existing diagram identity/revision 2 and original descriptions/code/status notes are preserved. No Confluence publication or application-code changes.

Draw.io SHA-256: `86191744b793b33c369da2e3d3125432d016d6de88fe4a531e4b5a25bdf1ddfa`

PNG SHA-256: `291e65be064ed7fd665adfe4b9221291e8765a3e6d553dc13b1909abbe9c8159`

The renderer and inspection notes are a manual attestation, not an automated visual check.
