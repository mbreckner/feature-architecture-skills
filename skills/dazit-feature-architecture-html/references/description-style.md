# Description style: DFEA-4758

Reference:
https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758

Use its organization and detail level, not its business scope, open points,
release decisions or exact version numbers. Reuse a saved reference snapshot
when available; fetching this example must not become a mandatory network
dependency for every feature.

## Existing FA: preserve unaffected sections

These conventions apply to initial creation and new or necessarily changed
content. For an existing FA, map the approved functional/contract changes to
`#` and lettered sections and patch only those parts. Keep unchanged rows and
subsections verbatim, including headings, links, identifiers and markup. Do not
rewrite them to match this reference. Ask first before a necessary
nonfunctional wording/formatting correction, and record that narrow exception.

## Component rows

Use `# | Component | FF? | Description`. Distinguish backend `-service` and
`-ui`; shared types, events/contracts, PAMS and release can be separate
components. Preserve stable row IDs across iterations. `FF?` is Yes/No/TBD;
state partial coverage by section in Description, for example "Yes, C/D only".

## Description cells

Organize substantive changes in lettered sections with short lists. A row
may start directly with its first bold section rather than an extra title:

```html
<p><strong>A) Extend domain model</strong> -
  <a href="ACTUAL_DOMAIN_PAGE_URL" rel="nofollow">Domain model</a></p>
<ul>
  <li>Describe the agreed field/type or relationship change and its purpose.</li>
  <li>State any agreed migration/default and existing-data implications.</li>
</ul>
<p><strong>B) Modify <code>ACTUAL_USE_CASE_NAME</code></strong> -
  <a href="ACTUAL_USE_CASE_PAGE_URL" rel="nofollow">Flow and inputs</a></p>
<ul>
  <li>Describe the changed rule, input/config entry or transition guard.</li>
  <li>Identify the input table or diagram section to update manually.</li>
</ul>
<p><strong>C) Extend <code>ACTUAL_ENDPOINT</code></strong></p>
<ul>
  <li>State the agreed request/response/filter change and affected callers.</li>
</ul>
```

The uppercase strings are placeholders, never deliverable feature content.
Use only actual documented or user-agreed identifiers.

Refinements learned from DFEA-4944 (architect's edits to rev 55):

```html
<p><strong>B) New use case "AbortAnalysisSeriesUseCase"</strong> (AK.G1-G3)</p>
<ul>
  <li>See <a href="SPECIFIC_USE_CASE_PAGE_URL">use case documentation here</a></li>
  <li>Guards, effect, events ...</li>
</ul>
<p><strong>D) Extend search analysis series</strong> (AK.G5)</p>
<ul>
  <li><code>GET /api/ui/analysis-series</code></li>
  <li>Status filter accepts <code>ABORTED</code></li>
</ul>
```

- The first bullet holds the most specific reference: a detail page link
  or the verified endpoint.
- AK IDs in parentheses after the section title replace a separate AK
  mapping table.

For UI rows, group by overview/detail/start form/modal and describe the
visible changes and gating. For events, distinguish a new consumer from a
new event type; include known contract/version and rollout consequences only
when decided.

PAMS rows name concrete application roles in the PAMS scheme
`prezius_%<TENANT>_@<resource>_#<operation>` (or tenant-less
`prezius_@<resource>` for cross-tenant administration). Link the
`Benutzerprofil` pages. State which existing roles are reused (e.g. the read
role all EMK profiles already have). Explain why a new role is needed (e.g.
`analysis_#update` is held by every EMK profile, so it cannot restrict
writes to `dbgr_emk_fachadmin`). Verify the profile pages before claiming
that a role exists or is missing.

Be concrete enough to estimate and implement, but do not explain Java helpers,
builders, source files, full schemas or every flow step. Important defaults,
uniqueness rules, lifecycle conditions and authorizations belong here.

Link domain-model, use-case, input/config and state-diagram pages at the
relevant section. State which parts need manual updates; never edit those
pages as part of this workflow.
