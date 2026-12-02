# DFEA-4916 - Validation of v1

Reviewed: 2026-12-02T17:08:12+01:00

## Automated checks

### validate_confluence_html.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v1/DFEA-4916-architecture.html: 2 tables, 10 numbered change rows, 1 macros (drawio)
OK - no findings
```

### validate_drawio.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v1/DFEA-4916-architecture.drawio: 53 vertices, 26 edges, 15 change markers
OK - no findings
```

### check_markers.py

```text
diagram markers (15 cells, 10 distinct): 1, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
table rows      (10 rows, 10 distinct): 1, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
OK - markers and table rows match
```

## Recorded visual review

Renderer: mxGraph 4.2.2 + official draw.io Shapes.js/mxArrows.js/flowchart stencils in local headless Google Chrome (network disabled); see v1/rendering.json

Viewed rendered PNG against the DFEA-3319 reference: grey canvas, dashed audit-/billing-/application-/input-scs boundaries, separate orange backend/UI boxes with DB/person glyphs, orange REST circles with straight UI->API connectors, blue new audit event hexagons, orange invoice event hexagons (#8), grey existing application/audit-cancel events, blue/orange/grey edges per lifecycle, DFEA-4758 feature-flag ribbon (dx=0, notch=15) with marker 9 on audit-ui only; labels readable, no legend; one accepted crossing (PaidEvent->audit-service edge over the producer bus into CreatedEvent); HTML macro 2041x1261 from model bounds

Draw.io SHA-256: `46ad780b71fe84d1241020d15455aef2b431421491243b0b9dfae510dbd76d75`

PNG SHA-256: `74e72fcf56262ec572a143559b1379461e12f6ef71520325798eb951a36f10a9`

The renderer and inspection notes are a manual attestation, not an automated visual check.
