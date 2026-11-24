---
name: create-feature-architecture
description: "Creates a Feature Architecture document for a DFEA feature. Given a Confluence feature page URL, analyzes the AKs, explores the affected repositories, and produces a 'Betroffene Systeme' table (in DFEA-3311 format) with links to affected Confluence use case pages and concrete descriptions of what needs to change there."
---

# What to do

Create a Feature Architecture for the DFEA feature at `<url>` (the Confluence feature page).

**Output files:**
- `~/development/DFEA-<number>/Feature-Architecture.md` — the "Betroffene Systeme" table
- `~/development/DFEA-<number>/<service>-domain-model-changes.md` — description of domain model field/enum changes (for manual Confluence updates)
- `~/development/DFEA-<number>/<service>-status-diagram-changes.md` — description of state machine changes (for manual Confluence updates)

**Do NOT modify any files in `~/development/projects/prezius-architecture/`.**
Use case changes are described directly in the Feature-Architecture.md with links to the relevant Confluence use case pages (see step 7).

Use **DFEA-3311** as the reference example for format and level of detail (see below).

---

## Step-by-step process

### 1. Fetch the feature Confluence page
Fetch the Confluence page at the given URL and extract:
- All AKs (Akzeptanzkriterien) — these drive what changes are needed
- The affected services mentioned ("Betroffene Systeme" if already partially filled)
- Any referenced sub-features (clones, linked tickets)

If the AKs reference status diagrams, progress steps, or infobanner changes, fetch those pages too (see "Key Confluence Links" below).

### 2. Fetch relevant domain / use case Confluence pages
Based on the AKs, identify and fetch the relevant use case pages. Key pages are listed under "Key Confluence Links" below. Always check:
- Status Transition Diagrams (to understand the state flow)
- The affected use case pages (CreateApplication, Accept, MarkAsPaid, etc.)
- The Domain Model pages (Application, Registration aggregates)
- The billing cost table (CreateInvoiceItemForApplication) if billing is involved

### 3. Explore the codebase
```bash
cd ~/development/projects
git -C prezius-application-scs pull origin master
git -C prezius-billing-scs pull origin master
git -C prezius-register-scs pull origin master
git -C prezius-common pull origin master
```
Explore the relevant service(s) to understand the current state: domain model, state graph config, use case handlers, guards, resolvers, event adapters.

### 4. Identify all affected services and changes
For each affected service, identify the specific components to change. Use the "Betroffene Systeme" table format from DFEA-3311 (see below).

### 5. Ask clarifying questions if needed
Before writing the document, ask the user if anything is ambiguous:
- Unclear scope (which AKs affect which service?)
- Inconsistencies found in Confluence documentation
- Design decisions not yet made (e.g. naming of new concepts)
- Dependencies on other features (are they already done, in progress, or planned?)

### 6. Create the Feature Architecture MD file
Write `~/development/DFEA-<number>/Feature-Architecture.md` with:
- A dependency note if this feature builds on another (e.g. DFEA-3311)
- The "Betroffene Systeme" table (format below)
- An AK coverage table mapping each AK to the component that implements it

### 7. Describe use case changes in the Feature Architecture (do NOT edit prezius-architecture files)

For each use case affected by the feature, describe the needed changes **directly in the Feature-Architecture.md** Betroffene Systeme table. Do **not** create or modify any files under `~/development/projects/prezius-architecture/`.

For each affected use case:
1. Find the Confluence page URL from the Use Cases section: https://confluence.bit.admin.ch/spaces/VSESYS1/pages/892451972/Use+Cases
2. Link to that Confluence page in the Description column
3. Describe concretely what needs to be changed there (new config table rows, new diagram nodes, updated flow steps, etc.)

Example format in the Description cell:
> **[(1) Create Application](https://confluence.bit.admin.ch/spaces/VSESYS1/pages/987333711)** — folgende Änderungen:
> - **RENEWAL Restrictions**: Eintrag `ASSAYER_LICENCE` hinzufügen — ...
> - **Required Document Types**: neue Zeilen für MELTERS_LICENCE ...

### 8. Document domain model changes
If the feature requires changes to the domain model (new fields, new enums, new classes, changed relationships):

1. **Describe field/enum changes** in `~/development/DFEA-<number>/<service>-domain-model-changes.md`.
   This file is used to manually update the Confluence domain model page. Include:
   - For each affected class: list new/changed/removed fields with their types and a brief description
   - For each new/changed enum: list new/changed/removed values with descriptions
   - Any notes on migration or backward compatibility

2. **Update structural changes** (new classes, new relationships) in the PlantUML model file at:
   `~/development/projects/prezius-architecture/microservices/prezius-<service>-scs/<service>-model.puml`
   Only add new classes and their relationships here — do **not** add fields or enum values to the puml (those are maintained in Confluence).

### 9. Document status diagram changes
If the feature requires changes to the state machine (new states, new transitions, changed guards):

Create `~/development/DFEA-<number>/<service>-status-diagram-changes.md` describing:
- New states and their meaning
- New or changed transitions (from state → to state, actor, guard condition)
- Removed transitions or states
- Which ApplicationFlowType(s) are affected (FULL, SHORT, DELETION, etc.)

This file is used to manually update the Confluence Status Transition Diagram page.

---

## "Betroffene Systeme" table format (from DFEA-3311)

The table has four columns: `#`, `Component`, `FF?` (Feature Flag), `Description`.

The Description column is detailed and includes:
- Numbered points for each logical group of changes
- Bullet lists for individual changes within each group
- Hyperlinks to Confluence use case pages (use the exact URLs from "Key Confluence Links" below)
- For use case changes: link to the Confluence page and describe what rows/nodes/steps to add or change there
- Code blocks for API changes (OpenAPI schema excerpts)

**Typical row structure for `prezius-application-scs`:**

| # | Component | FF? | Description |
|---|---|---|---|
| 1a | prezius-application-scs | no | Domain model changes (new fields, new enums, new classifier classes, state graph config) |
| 1b | prezius-application-scs | no | Use case and event changes (linked to Confluence pages) |
| 2 | prezius-register-scs | no | Config table updates (which RegistrationDetailTypes are now enabled) |
| 3 | prezius-billing-scs | no | Cost calculation and billing changes |

Number rows as `1a`, `1b`, `2`, `3`, etc. Add rows only for services that actually change.

---

## System Architecture Context

For system architecture context (service map, domain models, Confluence links, repository locations, event flows, state machines, PI context), use the baked-in knowledge from the `feature-architect` agent. If running without the agent, the key references are:

- **All Use Cases**: https://confluence.bit.admin.ch/x/hLwxNQ
- **All Domain Models**: https://confluence.bit.admin.ch/spaces/VSESYS1/pages/887580024/Domain+models
- **Status Transition Diagrams**: https://confluence.bit.admin.ch/spaces/VSESYS1/pages/982865385/Status+Transition+Diagrams
- **Reference feature (DFEA-3311)**: https://confluence.bit.admin.ch/spaces/EMK/pages/679356014/DFEA-3311+EMK+-+Marken+Bewilligungen+%E2%80%93+Bewirtschaftung+Erneuerungen+L%C3%B6schungen

All repositories are at `~/development/projects/`. Always `git pull origin master` before exploring.

---

## Diagram conventions

For all use case diagram conventions (node shapes, colors, subgraph boxes for feature changes, config table rules, file structure), follow the `create-usecase-description` skill exactly. Do not define or duplicate those conventions here.

**Important Mermaid pitfall:** Never use literal `{` or `}` inside node label text — Mermaid interprets them as diamond shape delimiters and will fail to parse. Replace curly braces with words (e.g. `/registrations/{id}/delete` → `/registrations/registrationId/delete`).
