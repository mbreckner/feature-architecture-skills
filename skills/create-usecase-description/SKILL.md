---
name: create-usecase-description
description: "Creates a Markdown use case description from a Confluence page URL. Produces a .md file with a Mermaid flowchart diagram, config tables, and input table — a 1:1 representation of the Confluence page content, following the agreed diagram and formatting conventions."
---

# What to do

Given a Confluence use case page URL, fetch the page and create a Markdown `.md` file that is a faithful 1:1 representation of the content. The output file goes into:

```
~/development/projects/prezius-architecture/microservices/<service-name>/usecases/<use-case-name>.md
```

Derive `<service-name>` from the Confluence page's space or content (e.g. `prezius-application-scs`, `prezius-register-scs`). Derive `<use-case-name>` from the page title (e.g. `create-application-usecase.md`).

---

## Step-by-step process

### 1. Fetch the Confluence page

Use the `atlassian-fetch_confluence_page` tool with the given URL. Extract:
- The page title → becomes the `# Heading` of the MD file
- A short business-oriented description (1–2 sentences) summarising what the use case does and what is important to know from a business perspective — **not technical details**
- All sections: Input, Diagram, Config / Mapping tables
- Any embedded draw.io diagrams (note their names; you will recreate them as Mermaid)

If the page references sub-pages (e.g. config details, expiry logic), fetch those too.

### 2. Identify the target service and file path

Map the Confluence space/page to the correct microservice folder:

| Confluence space/topic | Service folder |
|---|---|
| Application use cases | `prezius-application-scs` |
| Register / Create registrations | `prezius-register-scs` |
| Billing / Invoice | `prezius-billing-scs` |

Create the `usecases/` folder if it does not exist.

### 3. Reconstruct the diagram as Mermaid

Recreate the draw.io diagram from the Confluence page as a `flowchart TD` Mermaid diagram. Follow **all** conventions below.

### 4. Reconstruct config and mapping tables

Reproduce all tables from the Confluence page. Follow the table conventions below.

### 5. Write the MD file

Assemble the file following the structure below and write it to the target path.

### 6. Ask for feedback

After creating the file, ask the user if they are happy with the result or would like any adjustments.

---

## MD file structure

```
# <Page Title>

<1–2 sentence business description>

## Input

<input table if present>

---

## Use Case Diagram

<mermaid flowchart>

---

## Configs

### <Config section 1>

<table>

### <Config section 2>

<table>

...
```

---

## Diagram conventions (flowchart TD)

### Overall structure

- Always use `flowchart TD` (top to bottom). START node at the top, END node at the bottom.
- The main flow runs as a straight vertical spine from START to END.
- **Published events** are side effects: draw them with a **dotted arrow** (`-.->|publishes|`) branching off from the node that publishes them. They are not part of the main control flow and should not sit between the main flow nodes.
- **Trigger conditions** (e.g. `if applicationType=NEW_REGISTRATION`) belong on the **arrow** leading from the START node into the first process step — not inside the START node label itself. The START node label is only the event or trigger name.

### Node shapes

| Purpose | Mermaid shape syntax | Example |
|---|---|---|
| Start trigger | Stadium `([...])` | `START([PreziusApplicationApprovedEvent])` |
| End | Circle `((…))` | `END((End))` |
| Process step | Rectangle `[...]` | `CREATE_APP[Create Application in status DRAFT]` |
| Decision / condition | Diamond `{...}` | `TYPE{applicationType?}` |
| Error / exception | Stadium `([...])` with `error` class | `ERR([SomeException])` |
| Published event / command | Stadium `([...])` with `event` class | `EVENT([SomeEvent])` |
| External microservice | Rectangle `[...]` with `service` class | `SVC[prezius-application-service]` |
| External storage (S3 bucket) | Cylinder `[(…)]` with `storage` class | `BUCKET[(mark-image)]` |

### Escaping special characters in node text

**CRITICAL:** Mermaid uses `{` and `}` as diamond shape delimiters. If your node **text** contains literal curly braces (e.g. a URL path like `/registrations/{id}/delete`), Mermaid will misparse it as a shape.

**Rules:**
- Never use `{` or `}` inside node label text — replace them with words or omit them. For example: `/registrations/{id}/delete` → `/registrations/registrationId/delete`
- Similarly, `(` and `)` inside `([...])` stadium nodes can break parsing — use `\n` to split or rephrase.
- Backslash-escaped parentheses `\(\)` work in rectangle `[...]` and parallelogram `[/.../]` nodes but NOT in stadium `([...])` nodes.
- When in doubt, use a `["..."]` (quoted rectangle) which allows most special characters inside the quotes.

### Node colors (classDef)

Always define these **six** classes at the top of every diagram:

```
classDef process  fill:#d9ead3,stroke:#333333,color:#000000
classDef error    fill:#FFFFFF,stroke:#cc4125,color:#cc4125
classDef event    fill:#6fa8dc,stroke:#333333,color:#000000
classDef decision fill:#FFE599,stroke:#CC9900,color:#000000
classDef service  fill:#fce5cd,stroke:#333333,color:#000000
classDef storage  fill:#7AA116,stroke:#333333,color:#FFFFFF
```

Apply them with `class <nodeId> <className>` at the bottom of the diagram (after all edges):

| Class | Applied to |
|---|---|
| `process` | All process/action step rectangles |
| `error` | All exception/error terminal nodes |
| `event` | All published events, commands, or messages |
| `decision` | All decision diamonds |
| `service` | All external microservice nodes |
| `storage` | All external storage nodes (S3 buckets, etc.) |

START and END nodes have **no class** — they use the Mermaid default (purple).

### External service and storage calls

When a process step calls another microservice or writes to external storage, show this as a **dotted side-branch** off the calling node — do **not** put these nodes in the main vertical flow spine:

```
GET_APP[Get Application by id] -.->|calls| APPSERVICE[prezius-application-service]
UPLOAD[Upload mark image to S3] -.->|uploads to| S3_BUCKET[(mark-image)]
```

- Use `-.->|calls|` for microservice calls
- Use `-.->|uploads to|` (or a similarly descriptive label) for storage writes
- These side-branch nodes are purely informational and should not have outgoing edges back into the main flow

### Marking feature changes in diagrams

When a use case diagram contains nodes that were **introduced or changed by a specific feature**, wrap them in a **named subgraph box**:

```
subgraph DFEA4557["DFEA-4557"]
    NEW_NODE[New step introduced by this feature]
    MODIFIED_NODE[Existing step changed by this feature]
end
```

- The subgraph label is the feature ID (e.g. `"DFEA-4557"`)
- Only put truly new or modified nodes inside the box — unchanged surrounding nodes stay outside
- One subgraph per feature; use separate subgraphs if multiple features are marked
- **Do not** use node colors (green/orange/blue classDef) to mark feature changes — use the subgraph box only
- **No legend table** is needed in the file — the subgraph label is self-explanatory

### No code examples in use case diagrams

Do **not** include Java/code snippets in the diagram nodes. Keep node labels business-readable (e.g. `Compute applicationFlowType` not `ApplicationFlowTypeClassifier.classify(...)`).

---

## Config table conventions

### General rules

- Reproduce all config tables from the Confluence page as Markdown tables
- Keep column names identical to the Confluence page
- **Do not** add a "Change" column with emoji (🟢/🟠) — use the `When enabled?` column pattern instead (see below)

### "When enabled?" column

Every config table that tracks which features introduced which rows **must** include a `When enabled?` column as the **last column**:

| Scenario | Value |
|---|---|
| Row introduced by a known feature | Link to the feature's Confluence page: `<a href="<url>" target="_blank">DFEA-XXXX</a>` (opens in new tab) |
| Row not yet implemented | `not yet planned/implemented ⚠️` |
| Row from initial implementation (no specific feature) | `—` |

Example:

```markdown
| RegistrationDetailType | Which registrations? | When enabled? |
|---|---|---|
| RESPONSIBILITY_MARK | RESPONSIBILITY_MARK | — |
| PURCHASE_REGISTRATION | PURCHASE_REGISTRATION | <a href="https://confluence.bit.admin.ch/..." target="_blank">DFEA-4557</a> |
| COLLECTIVE_RESPONSIBILITY_MARK | COLLECTIVE_RESPONSIBILITY_MARK | not yet planned/implemented ⚠️ |
```

The `When enabled?` column is only required for config tables where this information is meaningful (typically mapping tables for types, flows, document types). It is **not** required for simple lookup tables (e.g. businessId generation parts, field mappings).

### No code examples in config sections

Do **not** add code blocks to explain config logic. Use a brief plain-text description (1–2 sentences) and a table. If classification logic is needed, express it as a table of `(input, input) → output` rows.

---

## File-level conventions

- **Title**: The exact page title from Confluence as `# Heading`
- **Business description**: 1–2 sentences immediately after the title, business-focused (not technical). Describe what the use case achieves for the business partner or EMK.
- **Section headers**: Use `##` for top-level sections (Input, Use Case Diagram, Configs) and `###` for sub-sections within Configs
- **Horizontal rules** (`---`) between every major section
- **No legend table** anywhere in the file
- **No feature-specific sections** (no "New: ... (DFEA-XXXX)" sub-sections) — feature changes are marked only via diagram subgraph boxes and `When enabled?` columns
- **No "— unchanged"** or **"🟠 modified"** annotations in section headings — headings describe the content, not the change history

---

## Reference examples

- `~/development/projects/prezius-architecture/microservices/prezius-application-scs/usecases/create-application-usecase.md` — canonical reference for overall structure and style
- `~/development/projects/prezius-architecture/microservices/prezius-register-scs/usecases/create-registrations-usecase.md` — reference for external service calls (`service` class), S3 bucket nodes (`storage` class), and trigger condition on arrow

When in doubt, match the structure and style of these files.
