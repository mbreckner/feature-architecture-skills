---
name: dazit-architecture-drawio
description: Create or update DaziT draw.io architecture diagrams with consistent component grouping, compact backend/UI boxes, lifecycle colors, integration symbols and release markers, English labels and a visually verified PNG preview. Use when a feature architecture diagram for a Confluence feature page is requested, created or modified.
---

# DaziT Feature Architecture Draw.io Diagrams

Produces a `.drawio` file that is attached to a Confluence feature page and
embedded there via the `drawio` macro. The numbered yellow markers in the
diagram are the anchor for the `# | Component | FF? | Description` table produced by the
`dazit-feature-architecture-html` skill — both must always be kept in sync.

For `feature-architecture-workflow`, use its approved draft directory
`feature-work/<KEY>/v<N>/` for the source and preview. Do not generate a numbered
version before approval or replace a ready version without the workflow's
explicit output-only correction authorization and helper operation. Reuse the previous
version's change IDs where the logical change is unchanged. The description
style reference is DFEA-4758; the bundled DFEA-3319 image remains the visual
reference, without importing either example's business scope.

Use the feature's actual systems, requirements and dependencies. Examples
illustrate documentation conventions, not a prescribed application, service
topology, integration pattern or release strategy.

## Reference material

- Shape library: `assets/DaziT Feature Architecture.xml`
  (draw.io library, `mxlibrary` JSON). Import in draw.io via
  *File → Open Library from → Device*. All style strings below are taken from
  this library and from published DaziT feature pages; prefer copying them
  verbatim over inventing new styles.
- Authoritative source pages (fetch if a detail is unclear):
  - Architecture DoR incl. `Color Code Map`, `Releasing`, `Anwendung Symbole`
    in the Confluence DaziT architecture space.
- Default visual reference: the bundled example image
  `assets/DFEA-3319-architecture-example.png`. **View this image with the
  view tool before drawing**; no Confluence fetch is needed.
  Use it to guide visual consistency in an English, reduced-scope architecture
  overview. Apply the conventions below rather than
  copying the reference feature's business scope or lifecycle colors.
- Only if the user explicitly supplies a different reference as a Confluence URL, use
  `download_confluence_page_with_attachments` to obtain the page, embedded
  draw.io source and exported PNG. **View the reference PNG**, not just its
  XML or page text. Reuse already downloaded reference files when available.
- Feature-flag reference: the pink `DFEA-4758` markers on
  [DFEA-4758](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809).
  They identify **Feature Flag**, not **Last Deployment**. Use the distinct
  library styles in the shape catalog below; magenta alone does not identify
  the release mechanism.

![DaziT architecture visual example (DFEA-3319)](assets/DFEA-3319-architecture-example.png)

## Default visual and component structure

- Use English for free-text labels. Preserve actual system, service, event,
  role and feature-flag identifiers.
- Place the application on a neutral gray canvas, with one **dashed SCS
  boundary per directly involved service**. Give the boundary its actual SCS
  name; the boundary is structural grouping, not a lifecycle-colored component.
- Respect ownership boundaries: shared platform artifacts such as **PAMS
  profiles belong outside the business application's canvas**, not inside
  Prezius merely because its services use those profiles.
- Inside each SCS boundary, draw separate compact **backend** and, where
  affected, **UI** boxes. Label them with their actual identifiers, such as
  `example-service` and `example-ui`. This does not
  mean separate deployments. Omit UI boxes for backend-only scope.
- Default component proportions: **180-200 x 80 px**, regular 12 px text,
  rounded corners and a 2 px `#333333` outline. Widen a box for a long name
  rather than making it a large square or adding internal workflow text.
- Backend boxes have the small outlined database glyph only when the backend
  owns persistent storage. UI boxes have the outlined person glyph. Put these
  at the upper-left and the yellow change identifier at the upper-right.
- Use matching backend/UI table IDs: simple separate numbers or `1a` on the
  backend and `1b` on its UI. Preserve existing IDs across versions and reuse
  IDs on related interfaces/events as appropriate; do not
  put unrelated backend and UI markers on a single combined rectangle.
- Show principal integrations, but **include every event whose contract or
  version changes in the feature**. An existing publisher/consumer connection
  does not make its changed event optional. Put event hexagons near their producer,
  inside its SCS boundary where practical, and circles on providing backends
  for synchronous APIs. Use rounded orthogonal connectors with filled
  `classic` arrowheads as in the reference.
- Attach compact magenta release markers to the component that actually
  interprets the release mechanism. For a UI-only flag, attach them to the
  **UI boxes**, not banners over every backend or the whole SCS. Use the
  Feature Flag ribbon, not the Last Deployment arrow.
- Match proportions, spacing, typography, icons and connector style across
  the whole drawing. Keep correct feature-specific lifecycle colors: a
  service that was new/blue in a reference may now be existing/changed/orange.

## Workflow

1. Clarify the scope: which application, which feature (Jira key),
   which systems/microservices are *directly* involved.
2. View the bundled example image, or a reference explicitly supplied by the user.
3. List every element with its lifecycle state (existing / changed / new /
   deleted) **before** drawing. The state drives the fill color. Build the
   changed-event inventory from the architecture description, not from an old
   diagram; keep each new or version-changed event as its own named node.
4. Assign change numbers. Every changed/new element and every new/changed
   relationship gets a number; use `4a`, `4b`, … for sub-steps of one logical
   change.
5. Lay out the SCS/backend/UI hierarchy on a grid, then emit the XML.
6. Run `scripts/validate_drawio.py <file>.drawio` and fix all errors and
   layout warnings.
7. Render the actual diagram locally, visually compare it with the reference
   and correct any layout/style differences. Export the current PNG preview.
8. Keep the component table and draw.io macro dimensions in the Confluence
   HTML in sync. Cross-check all changed-event identifiers against the
   inventory so a matching set of yellow markers cannot hide missing events.
   A validator pass alone does not complete visual review.

## Scoping rules (from the DoR)

- Show only as much context as is needed to understand the change — not the
  whole Fachapplikation.
- Show only microservices directly involved in the feature.
- Show each SCS once, with its backend/UI children; avoid repeated service
  boxes for separate lifecycle-flow sections.
- Do not draw Config-Service or `ConfigChangedEvent` internals needed to
  implement a feature flag.
- Do not copy the business use case into the drawing.
- Do not add automatic legends, color keys or generic explanatory text such
  as "Principal integrations only", "Event versions and secondary consumers
  remain in the component description" or "Orange: changed existing element".
  Keep scope explanations, omitted-consumer notes and drawing conventions in
  the accompanying documentation. Add a legend only if explicitly requested.
- Open architecture questions belong in the HTML column, not in the diagram.
- Leave use-case lists, rules, detailed payloads and secondary consumers in
  the English HTML description. For new functionality, that description says
  "Use cases need to be defined" plus a short service responsibility; do not
  invent use-case names or API routes to fill the diagram.

## File skeleton

```xml
<?xml version='1.0' encoding='utf-8'?>
<mxGraphModel background="#FFFFFF" grid="1" guides="1" style="default-style2">
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0" value="Layer 0"/>
    <!-- application canvas, nested SCS/backend/UI vertices and edges -->
  </root>
</mxGraphModel>
```

- IDs are plain increasing integers starting at `2`, unique across the file.
- Vertices: `vertex="1"` + `<mxGeometry as="geometry" x y width height/>`.
- Edges: `edge="1"` + `source` + `target` + `<mxGeometry as="geometry"
  relative="1">` and an optional `<Array as="points">` of waypoints.
- Do not carry over `gliffyId=...` from the library — it is editor metadata.
- Use real parent-child relationships: canvas -> SCS boundary -> backend/UI
  -> icons, interfaces and markers. Attach a flag to its interpreting
  component. Child coordinates are relative; resolve them when computing
  overall bounds. Border-mounted interfaces may use negative offsets.

## Color code map

| Element / arrow | New (`blue`) | Changed (`orange`) | Existing / unchanged (`grey`) |
|---|---|---|---|
| Microservice (backend / UI) | `fillColor=#9fc5e8`, stroke `#333333` | `fillColor=#f9cb9c`, stroke `#333333` | `fillColor=#e2e2e2`, stroke `#333333` |
| Kafka event / command (hexagon) | `fillColor=#9fc5e8`, stroke `#333333` | `fillColor=#f9cb9c` (new schema version), stroke `#333333` | `fillColor=#e2e2e2` (no new version), stroke `#333333` |
| Synchronous REST API (circle) | `fillColor=#9fc5e8` (new endpoint), stroke `#333333` | `fillColor=#f9cb9c` (changed endpoint), stroke `#333333` | `fillColor=#e2e2e2` (unchanged endpoint), stroke `#333333` |
| Publishing / consuming / REST arrow | `strokeColor=#518ad6` (service newly publishes/consumes an existing or new event, newly calls a REST API, or adds a new link) | `strokeColor=#ff9c51` (existing publisher/consumer updated to a new event version, or existing caller updated to a changed REST API) | `strokeColor=#666666` (existing relationship with no new event version or REST API change) |

Other fixed colors:
- Application canvas / external system container: `fillColor=#d9d9d9` (neutral structural background, not a lifecycle state)
- Deleted element: red cross `fillColor=#cc0000`, `strokeColor=#cc0000`
- Change number marker: `fillColor=#ffff00` ellipse, `strokeColor=#000000`
- Feature Flag: `fillColor=#ff00ff` notched ribbon, white Jira-key label (`fontColor=#ffffff`)
- Last Deployment: `fillColor=#ff00ff` deployment arrow, distinct from the feature-flag ribbon

For the default visual format, use `#d9d9d9` for the neutral application
canvas and foreign-system containers, with transparent (`fillColor=none`)
SCS boundaries. These backgrounds do not indicate a component lifecycle
change. Keep state colors on the actual backend/UI/event/interface elements.

An outlined database glyph uses `fillColor=none`, showing the owning component's
fill beneath it. A new table/projection in an existing database is **not** a
new database and must not turn this glyph blue. Use state-colored cylinders
for genuinely separate/new/changed stores.

Always use these lower-case static colors; never the `light-dark(...)` editor
variants from the newer library entries.

## Shape catalog (reference-consistent defaults)

Backend / UI component (rounded rectangle; change `fillColor` for its state):
```
shape=rect;rounded=1;arcSize=15;absoluteArcSize=1;shadow=0;strokeWidth=2;fillColor=#e2e2e2;strokeColor=#333333;opacity=100.0;html=1;nl2Br=0;verticalAlign=middle;align=center;spacingLeft=8;spacingRight=6;whiteSpace=wrap;fontStyle=0;fontSize=12;
```

Application canvas (neutral gray, thin border, label on top):
```
shape=rect;shadow=0;strokeWidth=1;fillColor=#d9d9d9;strokeColor=#000000;opacity=100.0;dashed=1;fixDash=1;dashPattern=8.0 8.0;html=1;nl2Br=0;verticalAlign=top;align=center;whiteSpace=wrap;fontStyle=0;fontSize=12;
```

SCS boundary (transparent, dashed 2 px outline, regular label on top):
```
shape=rect;shadow=0;strokeWidth=2;fillColor=none;pointerEvents=0;strokeColor=#000000;opacity=100.0;dashed=1;fixDash=1;dashPattern=8.0 8.0;html=1;nl2Br=0;verticalAlign=top;align=center;whiteSpace=wrap;fontStyle=0;fontSize=12;
```

Foreign-system container: use the SCS boundary style with
`fillColor=#d9d9d9` and omit `pointerEvents=0`.

Backend database glyph (20 x 20 px at child `x=10`, `y=10`; outlined):
```
strokeWidth=2;html=1;shape=mxgraph.flowchart.database;whiteSpace=wrap;rounded=1;shadow=0;opacity=100;strokeColor=#333333;align=center;verticalAlign=middle;spacingLeft=8;spacingRight=6;arcSize=15;absoluteArcSize=1;fontSize=12;fillColor=none;resizable=0;
```

Dedicated database / S3 storage (large labeled cylinder; state-colored):
```
shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=9;shadow=0;strokeWidth=2;fillColor=#9fc5e8;strokeColor=#333333;opacity=100.0;html=1;verticalAlign=middle;align=center;whiteSpace=wrap;fontStyle=1;fontSize=12;
```

Event / Kafka domain event (hexagon, label = event name; `fillColor=#9fc5e8` new, `#f9cb9c` new version, `#e2e2e2` unchanged):
```
shape=hexagon;perimeter=hexagonPerimeter2;shadow=0;strokeWidth=2;fillColor=#e2e2e2;strokeColor=#333333;opacity=100.0;html=1;nl2Br=0;verticalAlign=middle;align=center;whiteSpace=wrap;size=0.135;fontSize=11;
```

Command (Kafka command, e.g. `ExampleActionCommand`) — same
hexagon shape as an event, colored with the state of the *owning* system.
On the receiving side draw the async-command receiver symbol (rhombus):
```
shape=rhombus;perimeter=rhombusPerimeter;shadow=0;strokeWidth=2;fillColor=#e2e2e2;strokeColor=#333333;opacity=100.0;resizable=0;
```

Synchronous REST/HTTPS interface endpoint (small circle on the providing
side, per DoR `Anwendung Symbole`; `fillColor=#9fc5e8` new, `#f9cb9c` changed, `#e2e2e2` unchanged):
```
shape=ellipse;perimeter=ellipsePerimeter;shadow=0;strokeWidth=2;fillColor=#9fc5e8;strokeColor=#333333;opacity=100.0;resizable=0;
```

Configuration / PAMS role / API definition (document):
```
shape=document;size=0.2;shadow=0;strokeWidth=2;fillColor=#9fc5e8;strokeColor=#333333;opacity=100.0;html=1;nl2Br=0;verticalAlign=middle;align=center;spacingLeft=8;spacingRight=6;whiteSpace=wrap;fontSize=11;
```

Note (feature-specific annotation only when requested, not an automatic legend):
```
shape=note;size=10;shadow=0;strokeWidth=1;fillColor=#ffffff;strokeColor=#000000;opacity=100.0;html=1;nl2Br=0;verticalAlign=middle;align=center;whiteSpace=wrap;
```

Deleted element (red cross laid over the element):
```
shape=mxgraph.basic.cross2;dx=1;shadow=0;strokeWidth=1;fillColor=#cc0000;strokeColor=#cc0000;opacity=100.0;rotation=45.0;
```

Change number marker (26 x 26 px at/just inside the upper-right corner,
touching the border or slightly overlapping it; default child
`x=componentWidth-30`, `y=0`):
```
shape=ellipse;perimeter=ellipsePerimeter;shadow=0;strokeWidth=1;fillColor=#ffff00;strokeColor=#000000;opacity=100.0;html=1;nl2Br=0;verticalAlign=middle;align=center;whiteSpace=wrap;fontStyle=1;fontSize=11;
```

Feature Flag marker (compact magenta notched ribbon, typically 100 x 30 px;
white label = the feature's Jira key, as on DFEA-4758):
```
shape=mxgraph.arrows2.arrow;dy=0;dx=0;notch=15;shadow=0;strokeWidth=1;fillColor=#ff00ff;strokeColor=#333333;opacity=100.0;html=1;nl2Br=0;verticalAlign=middle;align=center;spacingLeft=1.6666666;spacingRight=0;whiteSpace=wrap;fontColor=#ffffff;fontStyle=0;fontSize=10;
```

Mount it at the interpreting component's lower-right corner, partially
overlapping its border (for a 180 x 80 UI: child `x=130`, `y=60`).
Keep its label, numbered release marker and ribbon tip clear of nearby boxes
and connectors. Do not use full-width magenta banners. Preserve `dx=0` and
`notch=15`; do not substitute the Last Deployment arrow and merely relabel it.

Last Deployment marker (separate magenta arrow, library size 60 x 30 px;
widen if displaying the `Last Deployment` label):
```
shape=mxgraph.arrows2.arrow;dy=0;dx=18.05;notch=13.22;shadow=0;strokeWidth=1;fillColor=#ff00ff;strokeColor=#333333;opacity=100.0;html=1;nl2Br=0;verticalAlign=middle;align=center;whiteSpace=wrap;fontColor=#ffffff;fontStyle=0;fontSize=10;
```

Mount this arrow only on the component deployed last when **Last Deployment**
is the agreed release mechanism. Both symbols use `mxgraph.arrows2.arrow`,
but their `dx` and `notch` parameters differ; they are not interchangeable.

UI person glyph: two outlined children in the upper-left. Body at
`x=10`, `y=20`, width 10, height 20:
```
shape=delay;shadow=0;strokeWidth=2;fillColor=none;strokeColor=#333333;opacity=100.0;rotation=270.0;
```
Head at `x=10`, `y=10`, width 10, height 10:
```
shape=ellipse;perimeter=ellipsePerimeter;shadow=0;strokeWidth=2;fillColor=none;strokeColor=#000000;opacity=100.0;
```

## Edge catalog

Existing / unchanged integration flow (grey) — use when an existing publisher,
consumer or REST caller continues without a new event version or API change:
```
edgeStyle=orthogonalEdgeStyle;shape=connector;curved=0;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#666666;strokeWidth=2;endArrow=classic;endFill=1;endSize=6;exitX=..;exitY=..;entryX=..;entryY=..;fontSize=11;
```

Changed integration flow (orange) — use when an existing publisher or consumer
has to be changed to a new event version, or an existing caller adapts to a
changed REST API:
```
edgeStyle=orthogonalEdgeStyle;shape=connector;curved=0;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#ff9c51;strokeWidth=2;endArrow=classic;endFill=1;endSize=6;exitX=..;exitY=..;entryX=..;entryY=..;fontSize=11;
```

New integration flow (blue) — use when a service publishes or consumes an
existing or new Kafka event for the first time, calls a REST API for the first
time, or introduces a new cross-component link:
```
edgeStyle=orthogonalEdgeStyle;shape=connector;curved=0;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#518ad6;strokeWidth=2;endArrow=classic;endFill=1;endSize=6;exitX=..;exitY=..;entryX=..;entryY=..;fontSize=11;
```

Fine semantic / configuration / catalog relation (no arrowhead):
```
shape=filledEdge;strokeWidth=1;strokeColor=#434343;fillColor=none;startArrow=none;startFill=0;startSize=6;endArrow=none;endFill=0;endSize=6;rounded=0;dashed=1;fixDash=1;dashPattern=1.0 1.0;edgeStyle=orthogonalEdgeStyle;
```

Permission / dependency (dashed, open arrow):
```
shape=filledEdge;strokeWidth=1;strokeColor=#000000;fillColor=none;startArrow=none;startFill=0;startSize=6;endArrow=open;endFill=0;endSize=10;rounded=0;dashed=1;fixDash=1;dashPattern=8.0 2.0;edgeStyle=orthogonalEdgeStyle;
```

Rules:

- Direction matters. `startArrow` and `endArrow` are not interchangeable:
  producer → event → consumer. A write-only relation (e.g. a service writing
  snapshots to S3) points **into** the store only, never both ways.
- Draw an asynchronous Kafka command as a command hexagon + receiver rhombus,
  never as a plain synchronous REST edge.
- Draw a synchronous REST integration with the interface circle on the
  providing side.
- Connect the actual callers, not whole combined SCS rectangles. A UI resolving
  a deeplink through its own backend must not be drawn as another backend
  calling that API. Use `entryPerimeter=0` when connecting to the mounted
  interface circle, as in the reference.
- An `N:1` / `1:N` concentrator may be used to reduce clutter; an `N:N`
  concentrator is forbidden (it makes the connections ambiguous).
- When a new interface replaces an old one that other consumers still use,
  draw both and number the new one.

## Layout rules

Bad routing (arrows crossing unrelated boxes, long detours) is the most
frequent review finding. Follow these rules:

- Arrange dashed SCS containers in readable rows/columns, with free routing
  corridors between them. Separate UI and backend horizontally where practical.
  Position events near the producer (above or beside it).
  Keep producer -> event -> consumer direction correct even for right-to-left
  flows; do not reverse arrows merely to fit a grid.
- Snap all coordinates to a 10 px grid. Keep ≥ 40 px horizontal and ≥ 20 px
  vertical gaps between elements; reserve a free routing corridor of at least
  40 px between lanes.
- Give each event/command its own slot. Prefer straight links where possible;
  rounded, axis-aligned bends around components are appropriate for this
  grouped SCS format.
- Distribute the anchors: use fractional `exitY` / `entryY` values (e.g.
  `0.133`, `0.24`, `0.347`, …) so several edges leaving one component do not
  overlap.
- Prefer a direct single-segment edge. Add `<Array as="points">` waypoints
  only to route around an element, and keep segments axis-aligned.
- Never route an edge through the interior of an unrelated element; the
  validator reports this.
- Put yellow identifiers at the upper-right of the component/event they
  annotate, not on a connector, label or neighboring box.
- Size the container so all children fit with ≥ 20 px padding.

## Change numbering

- Every change visible in the diagram has a numbered marker **and** a matching
  row in the HTML `# | Component | FF? | Description` table — identical spelling.
- The same number may be repeated on several elements when one logical change
  affects multiple components. The table still has one row per distinct ID.
- Elements that stay gray (existing, untouched) get no marker.
- If a numbered change is out of scope for this feature, say so explicitly in
  the table row — do not silently drop the marker.

## Releasing

Show how the feature is released; exactly one of:

- **Feature Flag** — compact magenta notched ribbon with the Jira key
  (`dx=0;notch=15`) on every interpreting component; use the full flag name
  in the separate Release row. Never use the Last Deployment arrow for a flag.
  For a UI-only flag, place it on each affected UI box, set those table rows'
  `FF?` to `Yes`, and leave background/backend rows `No`. If a backend also
  interprets the flag, mark it too. Gate only explicitly agreed functionality;
  do not infer backend or background-process coverage from a UI flag.
- **Permission / PAMS** — magenta flag on the required PAMS permission plus a
  document shape for the `App Role` / `BP Role` / `User Profile` and an edge
  from the authorizing microservice.
- **API Gateway** — magenta flag on the API Gateway configuration.
- **Last Deployment** — separate magenta deployment arrow
  (`dx=18.05;notch=13.22`) labelled `Last Deployment` on the component deployed
  last, not a feature-flag ribbon.

## Validation

### Structural checks

```bash
python3 scripts/validate_drawio.py path/to/FEATURE-architecture.drawio
```

Checks: XML well-formedness and skeleton, unique IDs, valid parent/source/
target references, geometry completeness, palette conformance, missing change
markers on non-gray elements, edges routed through unrelated elements and
overlapping elements.

Cross-check the markers against the Confluence column:

```bash
python3 scripts/check_markers.py path/to/FEATURE-architecture.drawio path/to/FEATURE-architecture.html
```

### Visual checks and preview

- Render the latest XML using an **actual draw.io/mxGraph renderer**, locally.
  A hand-drawn SVG approximation or validator result is not a visual check.
  Do not upload feature data to a third-party renderer.
- View the rendered output next to the reference PNG. Check gray canvas,
  dashed SCS boundaries, backend/UI separation, compact box proportions,
  regular text, database/person glyphs, interface circles, filled arrowheads,
  the correct release symbol (Feature Flag ribbon versus Last Deployment
  arrow), readable labels and uncrossed routes.
- Ensure all required stencil libraries are loaded, especially
  `mxgraph.flowchart.database`; an unknown-stencil fallback is not a successful
  render. When using a browser preview, bypass file-response caching or verify
  the loaded model matches the latest geometry before taking the screenshot.
- Save the verified preview beside the source as
  **`<JIRA-KEY>-architecture.png`**. Regenerate it after any XML/layout edit.
  Keep temporary renderer/browser files outside the feature repository and
  clean them up after closing task-owned processes.
- Update the HTML macro's `diagramWidth`/`height` from the actual model bounds,
  not the screenshot's padding. Preserve the real attachment revision.
- If visual rendering remains blocked after trying available methods, say so
  plainly; do not claim the diagram was visually verified.
- Within `feature-architecture-workflow`, validator and render runs may be
  delegated to `feature-source-collector`; the coordinator must still view the
  rendered PNG itself and fix any findings.

## Final checklist

- [ ] `mxGraphModel` has white background, `grid="1"`, `guides="1"`,
      `style="default-style2"`.
- [ ] Only directly affected systems are shown.
- [ ] Shared platform artifacts, including PAMS profiles, are outside the
      business application's boundary.
- [ ] No unrequested legend, color key or generic explanatory note is shown.
- [ ] English labels; one neutral dashed boundary per SCS, with separate
      backend/UI boxes matching the component-table rows.
- [ ] Existing = gray, changed = orange, new = blue, deleted = red cross.
- [ ] Compact rounded components, regular 12 px text, 2 px `#333333` border.
- [ ] Containers dashed, top-aligned label, `dashPattern=8.0 8.0`.
- [ ] Outlined person/database glyphs match the reference; no new-database
      implication for a new entity/projection in existing storage.
- [ ] Events/commands hexagons, dedicated storage cylinders, configuration/roles
      documents, REST endpoint circles, async command receivers rhombi.
- [ ] Every new or version-changed event from the architecture inventory is
      shown explicitly, with its canonical identifier and correct producer.
- [ ] Every non-gray element carries a yellow marker with a table counterpart.
- [ ] Rounded orthogonal connectors and filled classic arrowheads;
      new relationships `#518ad6` (blue), changed version/API relationships
      `#ff9c51` (orange), unchanged ones `#666666` (grey).
- [ ] Edge directions correct; no unintended bidirectional arrows.
- [ ] Compact magenta release markers on the actual interpreting components;
      Feature Flag ribbons use `dx=0;notch=15`, not the Last Deployment arrow
      (`dx=18.05;notch=13.22`). UI-only flags are on UI boxes, with full
      names/coverage in the Release row.
- [ ] No Config-Service internals, no `N:N` concentrator.
- [ ] Validator reports no errors and no routing warnings.
- [ ] Latest rendered diagram visually compared with the reference; current
      PNG preview saved and HTML bounds synchronized.
