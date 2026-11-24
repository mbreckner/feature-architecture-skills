# Description style: DFEA-4758

Reference:
https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758

Use its organization and detail level, not its business scope, open points,
release decisions or exact version numbers. Reuse a saved reference snapshot
when available; fetching this example must not become a mandatory network
dependency for every feature.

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

For UI rows, group by overview/detail/start form/modal and describe the
visible changes and gating. For events, distinguish a new consumer from a
new event type; include known contract/version and rollout consequences only
when decided. PAMS rows state the role/tenant/action scope.

Be concrete enough to estimate and implement, but do not explain Java helpers,
builders, source files, full schemas or every flow step. Important defaults,
uniqueness rules, lifecycle conditions and authorizations belong here.

Link domain-model, use-case, input/config and state-diagram pages at the
relevant section. State which parts need manual updates; never edit those
pages as part of this workflow.
