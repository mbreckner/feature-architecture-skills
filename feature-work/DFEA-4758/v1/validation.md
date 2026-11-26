# DFEA-4758 - Validation of v1

Reviewed: 2026-11-26T13:34:11+01:00

## Automated checks

### validate_confluence_html.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4758/v1/DFEA-4758-architecture.html: 3 tables, 16 numbered change rows, 9 macros (code, drawio, status)
OK - no findings
```

### validate_drawio.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4758/v1/DFEA-4758-architecture.drawio: 85 vertices, 33 edges, 28 change markers
OK - no findings
```

### check_markers.py

```text
diagram markers (28 cells, 16 distinct): 1, 10, 11, 12, 13, 14, 15, 16, 2, 3, 4, 5, 6, 7, 8, 9
table rows      (16 rows, 16 distinct): 1, 10, 11, 12, 13, 14, 15, 16, 2, 3, 4, 5, 6, 7, 8, 9
OK - markers and table rows match
```

## Recorded visual review

Renderer: Local Python + headless Chrome 156.0.8078.47 with mxGraph 4.2.2 and official draw.io stencils

Updated v1 edge stroke colors in place (25 orange #ff9c51 changed version/API flows, 5 blue #518ad6 new publish/consume/call flows, 3 grey #666666 unchanged flows); geometry, bounds (2261x1831), external PAMS, absence of legend, and all 10 changed event nodes unchanged from prior verified layout.

Draw.io SHA-256: `7c5a4aa39b884f2fb3e5fd64b187ec4619536729ec1a8e6894083c992e20c807`

PNG SHA-256: `0e15a5992742395df794772308b1bfbf252d319b15648e23b14f9fcc402a61dc`

The renderer and inspection notes are a manual attestation, not an automated visual check.
