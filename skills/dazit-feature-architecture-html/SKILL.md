---
name: dazit-feature-architecture-html
description: Create or update the English Confluence architecture-column HTML for a DaziT feature page, using a component-based change table, separate backend/UI rows, concise use-case scope and a matching draw.io diagram. Use when a feature architecture description for Confluence is written, updated or prepared for copy-paste.
---

# DaziT Feature Architecture — Confluence Column HTML

Produces **only the content of the architecture cell** of a DaziT feature page,
i.e. the `<td>` body of the `Betroffene Systeme (Architektur) -` row. The
result is pasted into the existing Confluence page (source editor / storage
format), so the rest of the page and any manual edits made there stay intact.

Always produced together with the diagram from the
`dazit-architecture-drawio` skill — the yellow markers in the diagram and the
`#` column of the change table must match exactly.

For `feature-architecture-workflow`, generate only after its recorded review
approval, in the supplied `feature-work/<KEY>/v<N>/` draft directory. Never
replace a ready version or create a separate feature folder under development.
Read the previous local version as well as published content; do not lose
agreed local changes that have not yet been pasted into Confluence.

Use the feature's actual systems, requirements and dependencies. Examples
illustrate documentation conventions, not assumed business functionality or
required platform integrations.

## Language and reference format

- Write headings, descriptions, scope notes, open questions and release notes
  in **English** by default, even when the feature definition is German.
  Preserve actual identifiers, role names, topic names and quoted UI labels.
- Use the component-based format:
  **`# | Component | FF? | Description`**. Use
  [DFEA-4758](https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758)
  for description structure and level of detail; ignore its open points and
  feature-specific scope. See `references/description-style.md`. The companion
  diagram skill's DFEA-3319 image remains the visual layout reference.
- Keep this an architecture/scope description, not detailed use-case
  specifications. Link existing detail pages instead of copying their content.
- Read an existing published architecture cell before replacing it; preserve
  manual additions and attachment metadata as described below.
- **Learn from the architect's edits.** When the published cell differs from
  the last local version, treat the published cell as the baseline: keep
  renamed identifiers, added links, endpoints and columns, and removed
  sections removed. Keep `ac:emoticon` review markers (warning/cross) that
  the architect placed. They are review markers: never add, move or remove
  them yourself. List the taken-over edits in the version's change log.

## Incremental updates: no wording drift

Use the authoritative existing HTML as the baseline, not as inspiration for a
freshly worded column. Before editing, map the agreed changes to `#` rows and
their lettered sections.

- A row with no functional change stays completely verbatim, including its
  Description, headings, links, identifiers, markup, order and review markers.
  Within a changed row, copy unchanged lettered sections and accurate
  paragraphs verbatim; edit only the required rules/contracts.
- Do not restyle, rephrase, condense, translate, fix grammar or retrofit newer
  description conventions in unaffected sections. The guidance below is for
  initial creation and new or necessarily changed content, not permission to
  rewrite the baseline.
- A necessary nonfunctional correction is an exception: explain the exact
  `#`, reason and minimal replacement, then ask the user before changing it.
  Keep the rest of that section intact.
- Verify preserved raw HTML blocks against the baseline, not just normalized
  text or functional equivalence. The change log and user overview must
  distinguish changed sections, verbatim-preserved sections and approved
  wording-only exceptions.
- Preserve unchanged macro instances and attachment metadata. If the diagram
  source did not change, do not edit its XML or replace its matching real PNG
  merely because the HTML was corrected; recheck the hashes and preview under
  the workflow's HTML-only correction rules.

![DaziT architecture visual example (DFEA-3319)](../dazit-architecture-drawio/assets/DFEA-3319-architecture-example.png)

This image is skill reference material only; do not include it in the generated
feature-page fragment in place of that feature's own diagram.

## Output contract

- One `.html` file per feature version, named `<JIRA-KEY>-architecture.html`,
  stored next to the `.drawio` and `.png` in the coordinator's draft directory.
- The file is a **fragment**, not a document: a single
  `<div class="content-wrapper"> … </div>`. No `<html>`, `<head>` or `<body>`.
- Confluence storage format (XHTML): every tag closed, attributes quoted,
  `&amp;` / `&lt;` / `&gt;` escaped, `<br/>` and `<hr/>` self-closed.
- When updating an already published page, patch only the affected column
  sections and carry the rest forward verbatim. Tell the user to replace the
  cell content; never regenerate the whole page. If the published version
  contains manual additions (e.g. an embedded
  diagram macro with a specific `revision`), fetch the published storage
  format first and preserve those parts verbatim.

## Structure of the column

```html
<div class="content-wrapper">
  <p><strong><!-- drawio macro --></strong></p>
  <p><em>Scope note / global conventions note (optional)</em></p>
  <table class="wrapped" data-mce-resize="false">
    <colgroup>
      <col style="width: 60.0px;"/>
      <col style="width: 230.0px;"/>
      <col style="width: 60.0px;"/>
      <col/>
    </colgroup>
    <tbody>
      <tr><th>#</th><th>Component</th><th>FF?</th><th>Description</th></tr>
      <tr>
        <td><strong>1a</strong></td>
        <td><code>example-scs</code><br/>Domain / use cases</td>
        <td>No</td>
        <td><!-- concise backend scope --></td>
      </tr>
      <tr>
        <td><strong>1b</strong></td>
        <td><code>example-ui</code></td>
        <td>Yes</td>
        <td><!-- concise UI scope, if this UI interprets the feature flag --></td>
      </tr>
      …
    </tbody>
  </table>
  <h3>…optional detail sections…</h3>
</div>
```

1. **Diagram** — the drawio macro, inside the `content-wrapper`.
2. **Component change table** — `class="wrapped"`, header row
   `# | Component | FF? | Description`.
3. **Short detail sections** — status model (target), dependencies/open
   questions and authorization matrix where useful. Include schemas,
   OpenAPI or configuration only when already defined and relevant. Do **not**
   add a separate acceptance-criteria mapping table: the AK IDs in the
   section headings are enough. Do not add placeholder notes such as
   "Diagram pending"; report a missing diagram to the user instead.

## Components and use-case scope

- Group related rows by SCS, with separate backend and UI rows. Simple numbers
  as in DFEA-4758 or `1a`/`1b` are both valid; preserve existing IDs when updating
  a version instead of renumbering for cosmetic grouping.
- Put the actual backend `-service` or `-ui` identifier in **Component**, optionally followed
  by a short scope label such as `Domain / use cases` or `Document use cases`.
  The diagram has separate backend and UI boxes inside that SCS boundary;
  these rows and their yellow markers must correspond.
- Put **Yes**, **No** or **TBD** in **FF?**. `Yes` means the component in this
  row interprets a feature flag for the described functionality. For a UI-only
  flag, the UI row is `Yes` and background/backend rows are `No`; do not imply
  that the whole SCS is gated. Explain partial coverage in Description.
  Use `TBD` only for an explicitly unresolved release decision.
- Start Description with a bold one-line title or its first bold lettered
  section. Divide larger rows by domain model, actual use case, endpoint or
  integration: **A) Extend domain model**, **B) Modify <use case>**,
  **C) Extend <endpoint>**, etc., each followed by concise scope facts.
- **Changed existing use cases:** name the actual use case(s) in `<code>` and
  link their Confluence flow/input pages. Describe the changed rule, input,
  config, trigger or guard; group cases sharing a policy or lifecycle change.
  Mention agreed endpoint request/response changes under their own section
  where useful, without duplicating the complete OpenAPI specification.
- **Link at the actual change.** Link each changed use-case name in the bullet
  describing its change to the specific Confluence use-case/flow page, so
  developers can open the affected diagram directly. A generic parent link
  such as "Application use cases" in the section header is not sufficient.
  Use a supplied diagram anchor when available; never invent one. Preserve
  existing headers and do not retrofit links in unrelated unchanged sections.
- **First bullet = concrete reference.** Start each lettered section with
  its most specific reference as the first bullet. Use the specific detail
  page ("See <a>use case documentation here</a>", "see <a>status transition
  diagram here</a>"), not only a parent page. For an endpoint section, use
  the actual verified endpoint (`GET /api/ui/analysis-series`). If no
  specific page exists yet, list it in `documentation-updates.md`.
- **New use-case names** follow the service's existing port naming
  (e.g. `AbortAnalysisSeriesUseCase` next to `FinishAnalysisSeriesUseCase`).
  Use such a name once it is agreed or documented.
- **New enum values:** prefer short names consistent with existing values
  (e.g. `ABORTED`, not a prefixed variant) and let the architect confirm them.
- **Domain model:** link its Confluence page and state agreed fields/types,
  enum/relationship changes and migration/default implications. Explicitly
  identify documentation changes for manual updates; do not update the pages.
- **New functionality not yet specified:** write **"Use cases need to be defined"**
  and a short note about what the service needs to do. Once names/scope are
  documented or explicitly agreed, use them normally. Do not invent use-case names,
  detailed steps, endpoint URIs, DTO fields or schema versions that have not
  been decided. For example:

  ```html
  <p><strong>C) New functionality</strong></p>
  <ul>
    <li><strong>Use cases need to be defined</strong> to provide the new
      business capability and its required API or event integrations.</li>
  </ul>
  ```

  Before using "Use cases need to be defined", check whether the function
  maps onto the existing lifecycle. If it is mainly "save data" plus an
  existing status transition, write it concretely instead: **Modify
  `<existing use case>`** (the changed trigger) plus "new use cases to save
  X (no status change)" and "new use case to Y (`FROM` → `TO`)". Name the
  existing use case whose effect it reproduces. Reserve the phrase for
  genuinely unspecified capabilities (e.g. an editor whose screens the lab
  still has to define).
- **Check AK wording before stating limitations.** Do not write "no editor",
  "fixed templates" or "fallback for all X" unless the AKs or an agreed
  decision say so. Also check the feature scope list (e.g. "Integration des
  Prüfberichteditors"). Map each "Bei Nicht-Standardfällen …" AK to the
  mechanism it names (e.g. a manual modal), not to a legacy path.
- **Existing events with legacy names:** when a new internal producer reuses
  an event such as `PreziusLegacyFileAvailableEvent`, say what it carries
  (document types) and that the contract is unchanged.

- Still identify required new consumers/producers or API capabilities:
  service, purpose, known event/topic and trigger. A new consumer of an
  existing event does not imply a new event type.
- **UI rows:** briefly name the affected overview/detail/form/modal surfaces
  and the required changes. Keep business rules in the backend row rather
  than duplicating them in every view.
- Give shared types, Kafka events/contracts, PAMS/authorization/configuration
  and **Release** their own rows
  when relevant. Keep detailed authorization matrices, dependencies and open
  decisions below the main table.
- Distinguish existing code, changes supplied by prerequisite features and
  additional scope of the current feature. Planned dependency work is not
  automatically an implemented baseline.

## Content required by the DoR

The column must let an architect judge DaziT conformance and let the teams
estimate. Cover:

1. **Context** — affected systems and the requirement per system.
2. **APIs and events** — new APIs/events, changed APIs/events, and
   dependencies (new publisher/subscriber of an existing event, new consumer
   of an existing API).
3. **Data model** — new entities, changes to existing entities, migration.
4. **System architecture** — new microservices, changes to existing ones.
5. **Open architecture questions** — stated explicitly, never hidden in
   assumptions.

Keep descriptions compact and link to detail pages instead of copying the
business use case or the feature description.

## Change table rules

- One row per **distinct change identifier**; identical identifier and spelling.
  A marker may be repeated on several diagram elements without duplicating
  its table row.
- Simple numbers (`1`, `2`, `3`) for top-level changes; `4a`, `4b`, … for
  sub-steps of one logical change.
- The number in the first cell is wrapped in `<strong>`.
- Each Description cell starts with a bold one-line title and short scope
  facts; use the component/use-case structure above. Include only the
  integration and data-model detail needed to understand and estimate scope.
- Reference identifiers in `<code>` (`example-service`,
  `ExampleEntityUpdatedEvent`, `payload.entityId`).
- Explicitly mark out-of-scope items instead of dropping the marker
  (*"deferred to a prerequisite feature"*, linking its actual Jira key).
- Link relevant jEAP/DaziT documentation from the component it belongs to
  (e.g. the relevant platform capability's how-to page) using
  `<a href="…" rel="nofollow">Title</a>`.
- Existing Kafka topics keep their registered names; do not rename them in the
  description.
- If the feature is released by feature flag / permission / API gateway /
  last deployment, describe it in its own numbered row matching the magenta
  marker, using the full flag or role name.

## Confluence macros

Draw.io attachment (`diagramName` = attachment name without extension;
bump `revision` when the attachment is re-uploaded):
```html
<ac:structured-macro ac:name="drawio" ac:schema-version="1" ac:macro-id="UUID">
  <ac:parameter ac:name="border">true</ac:parameter>
  <ac:parameter ac:name="diagramName">FEATURE-architecture</ac:parameter>
  <ac:parameter ac:name="simpleViewer">false</ac:parameter>
  <ac:parameter ac:name="width"/>
  <ac:parameter ac:name="links">auto</ac:parameter>
  <ac:parameter ac:name="tbstyle">top</ac:parameter>
  <ac:parameter ac:name="lbox">true</ac:parameter>
  <ac:parameter ac:name="diagramWidth">1264</ac:parameter>
  <ac:parameter ac:name="height">943</ac:parameter>
  <ac:parameter ac:name="revision">2</ac:parameter>
</ac:structured-macro>
```
Set `diagramWidth`/`height` from the current diagram bounds, not a copied
reference's dimensions. Use the actual uploaded attachment revision (`1` for
first publication); a local edit alone does not establish a new revision.

Code block (schemas, JSON configuration, OpenAPI). Long blocks use
`collapse=true`:
```html
<ac:structured-macro ac:name="code" ac:schema-version="1" ac:macro-id="UUID">
  <ac:parameter ac:name="language">avro</ac:parameter>
  <ac:parameter ac:name="title">4c. ExampleEntityUpdatedEvent (Extension)</ac:parameter>
  <ac:parameter ac:name="linenumbers">true</ac:parameter>
  <ac:parameter ac:name="collapse">true</ac:parameter>
  <ac:plain-text-body><![CDATA[…code…]]></ac:plain-text-body>
</ac:structured-macro>
```

PlantUML (renders a locally maintained `.puml` inline):
```html
<ac:structured-macro ac:name="plantuml" ac:schema-version="1">
  <ac:plain-text-body><![CDATA[@startuml name
…
@enduml]]></ac:plain-text-body>
</ac:structured-macro>
```

Status lozenge:
```html
<ac:structured-macro ac:name="status" ac:schema-version="1">
  <ac:parameter ac:name="colour">Green</ac:parameter>
  <ac:parameter ac:name="title">Yes</ac:parameter>
</ac:structured-macro>
```

Notes on macros:
- `ac:macro-id` must be a unique UUID per macro instance. Generate fresh IDs for
  new instances, not for unchanged existing macros.
- Code inside `<![CDATA[…]]>` is **not** HTML-escaped — keep it raw, but make
  sure it contains no `]]>` sequence.
- Everything outside CDATA **is** escaped.

## Detail sections

Use `<h3>` / `<h4>` inside the column for:

- **Schemas** — when defined, Avro IDL of new events and extensions to existing
  events, one collapsed code macro each, titled with the change number.
- **OpenAPI** — when defined, new or changed endpoints, collapsed code macro.
- **Configuration** — relevant integration settings, retention policies,
  storage protection and per-environment differences.
- **Open questions** — a short `<ul>` or table; never omit them.

- **Status model (target)** — when a lifecycle changes, a table
  `From | To | Trigger | Guard / effect | New? | Needed?`. The last column
  references the change section that describes the transition
  (e.g. "Described in #1B & #1C"); leave it empty for unchanged rows.

Do not inflate a scope-only description with speculative schemas, generated
configuration or a restatement of all acceptance criteria. Do not add an
AK-to-architecture mapping table; AK IDs belong in the section headings.
If there are no unresolved architecture questions, state that explicitly.

## Validation

```bash
python3 scripts/validate_confluence_html.py path/to/FEATURE-architecture.html
```

Within `feature-architecture-workflow`, validator runs may be delegated to
`feature-source-collector`; the coordinator fixes the findings.

Checks XHTML well-formedness with the Confluence namespaces bound, the
fragment shape, macro parameters, unique `ac:macro-id`s, CDATA sanity, table
the four-column component table, English FF values and unescaped ampersands.

Cross-check against the diagram:

```bash
python3 ../dazit-architecture-drawio/scripts/check_markers.py \
    path/to/FEATURE-architecture.drawio path/to/FEATURE-architecture.html
```

## Final checklist

- [ ] Single `div.content-wrapper` fragment, valid XHTML.
- [ ] Unchanged rows/lettered sections/paragraphs preserved verbatim against
      the baseline; only required edits and explicitly approved wording-only
      exceptions appear in the diff.
- [ ] Draw.io macro inside the `content-wrapper`, correct `diagramName` and
      actual published attachment `revision`, independent of the local version.
- [ ] English headings, descriptions, release notes and open questions.
- [ ] `wrapped` `# | Component | FF? | Description` table follows the diagram.
- [ ] Separate backend/UI rows grouped by SCS, matching the diagram structure.
- [ ] Each distinct yellow identifier has exactly one matching row.
- [ ] DFEA-4758-style domain/use-case/endpoint sections identify concrete changes
      and linked pages to update manually; unspecified new use cases are explicit.
- [ ] `FF?` uses Yes/No/TBD and accurately describes component-level coverage.
- [ ] Sub-steps use `4a` / `5a` style identifiers.
- [ ] Identifiers in `<code>`, jEAP/DaziT docs linked on the right component.
- [ ] Release mechanism (flag / permission / API gateway / last deployment)
      described with its full name.
- [ ] Data model changes and migrations stated.
- [ ] Open questions explicit.
- [ ] Acceptance criteria on the page reference the architecture numbers.
- [ ] Diagram visually reviewed and PNG preview current; macro dimensions match.
- [ ] Validators clean; the user is told to replace only the column content.
