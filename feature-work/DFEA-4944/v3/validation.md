# DFEA-4944 - Validation of v3

Reviewed: 2026-12-02T15:45:19+01:00

## Automated checks

### validate_confluence_html.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4944/v3/DFEA-4944-architecture.html: 2 tables, 4 numbered change rows, 1 macros (drawio)
OK - no findings
```

### validate_drawio.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4944/v3/DFEA-4944-architecture.drawio: 20 vertices, 4 edges, 5 change markers
OK - no findings
```

### check_markers.py

```text
diagram markers (5 cells, 4 distinct): 1, 2, 3, 4
table rows      (4 rows, 4 distinct): 1, 2, 3, 4
OK - markers and table rows match
```

## Recorded visual review

Renderer: mxGraph 4.2.2 + official draw.io Shapes.js/mxArrows.js/flowchart stencils in local headless Google Chrome (network disabled); see v3/rendering.json

Viewed rendered PNG against the DFEA-3319 reference: grey canvas, dashed analysis-scs/input-scs boundaries, separate orange backend/UI boxes with DB/person glyphs, orange REST circle with straight orange UI->API connector, grey PreziusLegacyFileAvailableEvent hexagon with straight grey producer/consumer connectors to the grey input-service, DFEA-4944 feature-flag ribbons (dx=0, notch=15) with marker 4 on service and UI, PAMS profiles document (#3) outside the canvas with dashed permission edge; no crossings, labels readable, no legend; HTML macro 1281x472 from model bounds

Draw.io SHA-256: `8e1de0419bc662dbbfddc7f4f2389e6a28abc7fc76c28caf993227bf6bcf3445`

PNG SHA-256: `89e8a5c5e4ca9a29b3d11f896c0b9e95506f676adff345fe10b19267681a10a1`

The renderer and inspection notes are a manual attestation, not an automated visual check.
