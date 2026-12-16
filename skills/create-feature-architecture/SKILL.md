---
name: create-feature-architecture
description: "Analyzes DFEA acceptance criteria, Confluence documentation and existing code for the review-first feature-architecture-workflow. Identifies affected components, architecture options, business questions and agreed changes without modifying application or architecture repositories."
---

# Feature architecture analysis

This is the analysis helper for `feature-architecture-workflow`, not a second
end-to-end process. For a direct feature architecture request, load that skill
and follow its intake, review gate and repository-local versioning.

Write only in the coordinator's current feature review or draft directory.
Never modify application repositories, `prezius-architecture`, PlantUML source
models, Confluence domain/use-case pages or Kafka registries. Do not pull,
switch branches or commit changes in those repositories.

## Evidence gathering

1. Read the saved feature page and additional user context. Extract every AK,
   including nested criteria, exclusions, referenced diagrams and dependencies.
   Distinguish requirements from an already published architecture proposal.
2. Read relevant use-case, input/configuration, domain-model, status, billing,
   UI-text and authorization pages. Use real discovered links, not guessed
   page URLs. Save necessary evidence and diagrams through the coordinator,
   which delegates the fetching to `feature-source-collector`.
3. Inspect only the relevant code and configuration. Record repository paths,
   commit IDs, dirty-worktree status and the baseline actually inspected in the
   source manifest (recording may be delegated to `feature-source-collector`;
   reading and interpreting the code stays with the coordinator). A current checkout is not automatically the latest master.
   If a newer baseline is necessary, ask rather than altering a checkout.
4. Separate implemented behavior, documented/planned prerequisite changes and
   the additional scope of this feature. Stored agent/domain knowledge is a
   starting point; verify facts that materially affect this architecture.
5. For later iterations, compare the new AKs/context with the previous version's
   snapshots and decisions. Identify additions, removals and changed rules.
   Map only the actual functional/contract deltas to affected `#` and lettered
   sections; identify the other sections for verbatim preservation.

## Before approval: initial or impact assessment

Use the coordinator's assessment template:

- One short, business-readable statement per affected component. No endpoint
  catalogue, payload schemas, implementation classes or technical flow details.
- **Only real architecture decisions** where **two or more viable ways** exist —
  never a restatement of feature requirements or every row of an architecture
  table. Apply the two-viable-ways test: if you cannot name a realistic
  alternative design that could have been chosen instead, omit it. Exclude
  direct AK mandates (adding enum values, required fields, fee amounts,
  uniqueness rules, standard PAMS role matrices), obvious baselines ("no new
  microservice"), mandatory caller adaptations of another decision, and simple
  draft typos fixed in place.
- Separate business questions: genuine ambiguous AKs, contradictions, missing
  business rules, or unresolved prerequisite scope — **not** simple typos or
  table mistakes that the author fixes directly. Cite the relevant AKs/pages and
  explain the impact of leaving the question open.
- Do not silently decide a rule, assume a prerequisite is finished, or treat
  a recommendation as approved. Record decisions through the coordinator.

## After explicit approval: concrete change scope

Prepare the content consumed by `dazit-feature-architecture-html` and
`dazit-architecture-drawio`. Use DFEA-4758's description style:

- For an existing FA, supply only the required changes, not rewritten
  descriptions of every component. Keep unchanged rows, lettered sections and
  accurate paragraphs verbatim from the authoritative baseline. Style guidance
  applies only to new or necessarily changed content. If a nonfunctional
  correction is necessary, explain the exact section/reason and ask the user
  first; do not silently include it in the feature scope.
- Separate actual backend `-service` and `-ui` components. Shared types, Kafka
  events/contracts, PAMS and release/configuration can be their own rows.
- Organize larger Description cells into **A) Extend domain model**,
  **B) Modify <actual use case>**, **C) Extend <actual endpoint>**, and further
  logical sections as needed. Do not force every component into the same groups.
- Describe the concrete business rule, agreed input/response change, integration
  trigger, data-model change, migration/default or authorization scope needed
  to understand the work. Avoid source-code walkthroughs and invented schemas,
  endpoint names or message versions.
- Link the affected domain-model and use-case pages directly in those sections.
  State which fields, config rows, input tables, diagram nodes, guards or
  transitions need manual documentation updates.
- Link the actual use-case name in its change bullet to the specific
  Confluence use-case/flow page, allowing developers to open the affected
  diagram directly. A generic use-case parent link in the header alone does
  not suffice. Reuse supplied links/anchors without inventing URLs; do not
  retrofit otherwise unchanged sections.
- Put those page/section changes in `documentation-updates.md`. For states,
  include from/to, actor, guard and affected flow; for the domain model, include
  agreed fields/types, enum values, relationships and migration implications.
  Describe changes only; do not edit the source pages or model files.
- Map AK IDs to architecture row IDs without restating all AK text. Keep IDs
  stable across versions, and explain removed or deferred scope.
- Keep open questions explicit. A deferred decision needs the user's recorded
  acceptance and an owner/dependency, not a hidden assumption.

## References

- Use cases: https://confluence.bit.admin.ch/spaces/VSESYS1/pages/892451972/Use+Cases
- Domain models: https://confluence.bit.admin.ch/spaces/VSESYS1/pages/887580024/Domain+models
- Status diagrams: https://confluence.bit.admin.ch/spaces/VSESYS1/pages/982865385/Status+Transition+Diagrams
- Description style: https://confluence.bit.admin.ch/spaces/EMK/pages/1651654809/DFEA-4758

Application repositories are normally under `~/development/projects/`; this is
read-only source context, not the output location. The `feature-architect` agent
and its domain-reference skills can supply bounded domain support; use
`kafka-expert` for a material messaging question. Do not launch them automatically.
