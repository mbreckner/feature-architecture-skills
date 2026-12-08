# DFEA-4916 - Validation of v1

Reviewed: 2026-12-08T14:03:03+01:00

## Automated checks

### validate_confluence_html.py

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v1/DFEA-4916-architecture.html: 2 tables, 10 numbered change rows, 3 macros (code, drawio)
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

Renderer: Existing local mxGraph 4.2.2 rendering with official draw.io Shapes.js/mxArrows.js/flowchart stencils; v1/rendering.json verified against current XML. No re-render: diagram source and PNG are byte-unchanged.

2026-12-08 publication synchronization from Confluence revision 86. Viewed the existing PNG again: component separation, labels, event inventory, colors and flag remain as previously reviewed. Draw.io, PNG and rendering report match their previous committed bytes; source hash matches rendering.json and bounds remain 2041 x 1261. Published HTML diagram macro metadata is preserved (dfea-4758-architecture, attachment revision 2). The synchronized component table is identical to the captured published table; one redundant content-wrapper is flattened. Open questions and schema text were preserved, not resolved or semantically validated.

Draw.io SHA-256: `46ad780b71fe84d1241020d15455aef2b431421491243b0b9dfae510dbd76d75`

PNG SHA-256: `74e72fcf56262ec572a143559b1379461e12f6ef71520325798eb951a36f10a9`

The renderer and inspection notes are a manual attestation, not an automated visual check.
