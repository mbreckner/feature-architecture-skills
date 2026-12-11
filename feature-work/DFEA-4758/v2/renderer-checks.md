# DFEA-4758 v2 — renderer and validator checks (technical record)

Scope: `feature-work/DFEA-4758/v2/` (legacy schema-1 layout; outputs stay at the top level of `v2/`).
Recorded 2026-12-10, local time CET (+01:00).
This file is technical output only. It does not approve the version, mark it Ready, or judge the visual result. The coordinator owns fixes and visual inspection.

## Inputs (not modified by these checks)

| File | Bytes | sha256 | mtime (unchanged by these checks) |
|---|---|---|---|
| `DFEA-4758-architecture.drawio` | 58097 | `ac7496a085654c256b8e66addb98119d2e815d263ffbd730b38ccf1af0dd10a7` | 2026-12-10 13:40:48 |
| `DFEA-4758-architecture.html` | 103182 | `b197093aacccfc8ec90d10524cc99be7641334668891ea1f6f1b958c99696f0b` | 2026-12-10 13:32:09 |

## 1. Existing skill validators

Run unmodified from the repository root. All three exited 0 with no warnings.

1. HTML validator (`skills/dazit-feature-architecture-html/scripts/validate_confluence_html.py`), exit 0:

```text
feature-work/DFEA-4758/v2/DFEA-4758-architecture.html: 3 tables, 16 numbered change rows, 5 macros (code, drawio, status)
OK - no findings
```

2. draw.io validator (`skills/dazit-architecture-drawio/scripts/validate_drawio.py`, default with layout checks), exit 0:

```text
feature-work/DFEA-4758/v2/DFEA-4758-architecture.drawio: 96 vertices, 52 edges, 25 change markers
OK - no findings
```

3. Marker cross-check (`skills/dazit-architecture-drawio/scripts/check_markers.py`, drawio vs html), exit 0:

```text
diagram markers (25 cells, 16 distinct): 1, 10, 11, 12, 13, 14, 2, 3, 4a, 4b, 5, 6, 7a, 7b, 8, 9
table rows      (16 rows, 16 distinct): 1, 10, 11, 12, 13, 14, 2, 3, 4a, 4b, 5, 6, 7a, 7b, 8, 9
OK - markers and table rows match
```

## 2. Actual mxGraph render

Supplied script, unmodified, run once:

```text
python3 /home/markusbreckner/.copilot/session-state/3f847b26-9dec-495d-9134-b767b828ce8a/files/agreements-plan/render_v2.py /home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4758/v2
```

- Exit code: 0 (single attempt).
- `--allow-no-sandbox`: not used. Chrome reported no sandbox failure; `no_sandbox_flag` is `false`.
- Browser: `/usr/bin/google-chrome`, "Google Chrome 156.0.8078.47" (as recorded in rendering.json).
- stdout:

```text
Rendered: /home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4758/v2/DFEA-4758-architecture.png
Model bounds: {'x': 19.5, 'y': 19.5, 'width': 3001, 'height': 1501} | screenshot: 3041 1541
All required shapes and database stencils rendered; no missing cells.
```

- Errors and warnings: none. rendering.json has `errors: []` and `missing_rendered_cells: []`.
- Chrome stderr (`render-work/chrome-stderr.log`, one line): `227530 bytes written to file .../render-work/raw.png`. No error, warning or sandbox text.
- Database stencil registered: true. Six database cells (ids 14, 21, 28, 35, 42, 51), all with stencil.
- Required shapes rendered: delay, document, ellipse, hexagon, mxgraph.arrows2.arrow, mxgraph.flowchart.database, rect.
- Session diagnostics (outside the feature folder): `files/agreements-plan/render-work/` (`raw.png`, `rendered-dom.html`, `preview-ac7496a0….html`, `chrome-stderr.log`, `profile/`).

## 3. Outputs and hashes

| File | Bytes | sha256 | mtime |
|---|---|---|---|
| `v2/DFEA-4758-architecture.png` (real preview) | 225324 | `22237d9432bcc02dc5501d80029dc2f4b0bd2e6d2ee70c93686856c61ad12b94` | 2026-12-10 13:50:53 |
| `v2/rendering.json` | 1642 | `fa9053c94dfb96260556f3742bd808df5dbccf0d43de9142e58acae0b82b9ba4` | 2026-12-10 13:50:53 |

- PNG: format PNG, mode RGB, 3041 × 1541 px (Pillow 10.2.0). Its sha256 equals `png_sha256` in rendering.json.
- Source: rendering.json `source_sha256` (`ac7496a0…dd10a7`) equals the current `.drawio` sha256. Match.
- The supplied script writes `rendering.json` directly into `v2/`, the legacy top-level location (same as `v1/rendering.json`). It was not moved.

## 4. Bounds

| Item | Value |
|---|---|
| model_bounds | x 19.5, y 19.5, width 3001, height 1501 |
| screenshot (20 px padding) | 3041 × 1541 |
| PNG | 3041 × 1541 |

## 5. Diagram macro dimensions (recorded, not changed)

The v2 HTML `drawio` macro has `diagramName` dfea-4758-architecture, `diagramWidth` 3001, `height` 1381 and `revision` 13.

- `diagramWidth` 3001 equals the model width.
- `height` 1381 does **not** equal the model height 1501 (difference 120 px).
- For comparison, the v1 macro had `diagramWidth` 2261 and `height` 1831, equal to its model bounds (2261 × 1831). Its PNG was 2301 × 1871 including padding.
- The validators do not check this. It is listed for the coordinator to decide.

## 6. Renderer assets

Folder: `files/agreements-plan/render-assets/` (flat names, as `render_v2.py` requires).
Provenance record: `files/agreements-plan/render-asset-staging/PROVENANCE.md`.

| File | Bytes | sha256 (restored) | v1 rendering.json record | v2 render used |
|---|---|---|---|---|
| `mxClient.min.js` | 810686 | `776997760826fa8352f3935ebe5a7be90337bc33972861530f160f47948ea43f` | same | same |
| `Shapes.js` | 391508 | `1b826d9457cc0f500c859dbd91d973ac136c73448972f33986c97c2d9fccff39` | `1dd4c2112b0eb31a90f326a27baef3d2a4ee8cae6f70530fc66455541a18915f` (**differs**) | `1b826d94…` |
| `mxArrows.js` | 132207 | `7a6231fe9ae7e0be22418a69671a2d428d81553b34a49dc482b8d247fc1a26d3` | same | same |
| `flowchart.xml` | 32931 | `115a5652f35ccc5def4ac8e3a47a13389e35e92971c9c77bf98a95abceb1d3c0` | same | same |

Sources:
- `mxClient.min.js`: npm `mxgraph@4.2.2`, tarball `https://registry.npmjs.org/mxgraph/-/mxgraph-4.2.2.tgz`, member `package/javascript/mxClient.min.js`. The tarball's sha512 matched the registry manifest. Downloaded and extracted only; no install and no lifecycle scripts.
- `Shapes.js`: `https://raw.githubusercontent.com/jgraph/drawio/dev/src/main/webapp/js/grapheditor/Shapes.js`
- `mxArrows.js`: `https://raw.githubusercontent.com/jgraph/drawio/dev/src/main/webapp/shapes/mxArrows.js`
- `flowchart.xml`: `https://app.diagrams.net/stencils/flowchart.xml`
- Network: public HTTPS GET requests and the npm registry only. No feature data, credentials, cookies or auth headers were sent.

**Open point, Shapes.js drift:** the file currently served at the v1 URL is not the revision v1 rendered. Testing LF/CRLF and final-newline variants of the current bytes did not reproduce the v1 hash. The GitHub commit-history API returned a rate-limit response for unauthenticated requests, so the v1 revision was not located. No credentials were used. The v2 render used the current revision, and rendering.json records its hash. Pinning the v1 revision would need a commit lookup.

## 7. Errors, blockers and items not run

- Validators: no errors and no warnings.
- Renderer: no errors, no missing cells, one attempt.
- Open points for the coordinator: the Shapes.js revision drift (section 6) and the macro height mismatch (section 5).
- Not run: `python3 scripts/run_tests.py`. It was not requested and no code was changed.
- Not touched: HTML, draw.io, approved sources, decisions, state and the renderer script. No Ready mark, no commit, no agents.

## 8. Concurrent changes observed during these checks (not made by these checks)

These files changed after 13:46:00 and were not written by the validators, the renderer or this helper's commands:

- `versions.md` (feature root), modified 13:50:19.
- `v2/documentation-updates.md`, modified 13:50:19.
- `v2/diagram-checks.json`, modified 13:52:06. It was not in v2 when the folder was first listed for these checks. Its content has `status` "passed" and `source_sha256` `ac7496a0…dd10a7`, which equals the current `.drawio` hash.

None of these files is an input to the three validators or the renderer. The HTML and draw.io inputs were last modified at 13:32:09 and 13:40:48, before the checks ran, and their hashes are unchanged. The validator and render results therefore apply to the current HTML and draw.io. The writer of the concurrent changes is not known to this helper; the coordinator should confirm they are expected.
