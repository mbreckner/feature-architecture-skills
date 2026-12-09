---
name: feature-architecture-workflow
description: "Creates and iterates Prezius DFEA feature architecture in the prezius-feature-work-mb repository. Captures Confluence pages and diagrams, produces a short initial assessment with options and business questions, waits for explicit user approval, then creates versioned English Confluence HTML and matching draw.io/PNG artifacts with decision and change history."
---

# Review-first feature architecture

Use this skill for a feature-page URL, additional feature descriptions, a
request to continue an architecture discussion, or changed AKs requiring a new
version. This is the coordinator: it owns analysis, decisions and artifacts,
and delegates only mechanical work (see **Delegation** below).

## Repository and language

- All feature work belongs in **`prezius-feature-work-mb/feature-work/<DFEA-KEY>/`**.
  Never create a feature folder directly under development or in another repo.
- When installed, `workspace-root` beside this SKILL.md points to the source
  repository. When running from the repository, use that repository root.
  The helper accepts `--repo <path>` for an explicit location. If neither
  resolves to this workspace, ask for the repo path; do not guess or create one.
- Write generated architecture, assessments, decision logs and history in
  **English**. Respond in the user's English or German. Raw source snapshots
  and quoted UI labels/identifiers retain their original language.
- Read `state.json`, `decisions.md`, `versions.md` and the latest assessment
  before resuming. They, not conversation memory alone, define the current stage.
- Read application and architecture repositories without modifying them.
  No pulls, checkouts, implementation changes, registry changes or Confluence
  publication. Do not edit the installed personal skills during feature work.

## Helpers and reused skills

Use `scripts/feature_work.py` from this skill for folder/state/history changes.
It uses only Python's standard library. Examples below use `<helper>` for its
absolute path; put `--repo <workspace>` before the command if needed.

```bash
python3 <helper> init DFEA-4758 --url '<actual feature URL>'
python3 <helper> approve DFEA-4758 --note '<actual user approval and decision IDs>'
python3 <helper> new-version DFEA-4758 --changes '<agreed scope summary>'
python3 <helper> ready DFEA-4758 --renderer '<actual local renderer>' \
  --visual-review '<actual visual inspection notes>'
python3 <helper> review DFEA-4758
python3 <helper> correct DFEA-4758 --note '<explicit request to correct the current version in place>'
```

`approve` records a human decision; it does **not** obtain approval. Never call
it because a recommendation seems sensible or the user merely says "continue".
`ready` records visual review; it does **not** render or inspect the diagram.

Use `create-feature-architecture` for evidence and change analysis,
`dazit-feature-architecture-html` for the HTML and
`dazit-architecture-drawio` for the diagram and real rendered preview.
The `create-usecase-description` skill is excluded from this workflow: do not
write into `prezius-architecture`.

Use `feature-architect` or `kafka-expert` only for a bounded question requiring
their separate context. Supply current snapshots, baseline and unresolved
decisions. They are read-only support, not decision makers or parallel owners
of the feature folder.

## Incremental edits: preserve unchanged text

When answers or review feedback affect an existing FA, patch the approved
baseline rather than regenerate its descriptions.

- Map each agreed functional, API/event-contract, authorization or release
  change to the smallest affected `#` and lettered section before editing.
  Keep a changed/unchanged/new/removed overview in the existing assessment or
  change log; an answered question alone is not a reason to rewrite text.
- If a `#` has no functional change, copy its entire row verbatim: wording,
  headings, identifiers, links, markup, ordering and review markers. Within a
  changed row, preserve unchanged lettered sections and still-accurate
  paragraphs verbatim. A changed parent row does not authorize rewriting all
  its children.
- Apply style guidance only to new or necessarily changed content. Do not
  paraphrase, shorten, translate, tidy grammar, rename headings, replace links
  or reformat unchanged sections for consistency.
- If unchanged text genuinely needs a nonfunctional correction, explain the
  reason and exact affected `#` first and obtain explicit user approval.
  Correct only that approved exception, not the surrounding wording.
- Compare preserved HTML blocks against the authoritative baseline before
  `ready`. Remove only your incidental rewrites; never erase the architect's
  edits or unexpected worktree changes. Resolve a conflicting baseline with
  the user instead.
- Report which sections changed and which stayed verbatim, separately from
  functional-scope equivalence. Identify any approved wording-only exception.
  The normal approval and version/correction gates still apply.

## Delegation

To save tokens, delegate mechanical work to the `feature-source-collector`
agent and pass `model: claude-haiku-5.5` explicitly in the task call:

- fetching and saving the feature page, the linked pages the coordinator
  selected, and their attachments/diagrams verbatim into `sources/`;
- updating `sources/manifest.json` entries;
- recording repository baselines (commit, branch, dirty state);
- running the HTML/draw.io/marker validators and the local PNG render.

Give it the absolute target directory, the exact URLs/page IDs or commands,
and the expected report. Independent fetches may run as parallel collectors.

The coordinator (main model) keeps everything requiring judgment: choosing
relevant links, reading the saved sources itself, AK extraction, code reading,
assessment, decisions and business questions, writing HTML/draw.io/markdown
artifacts, fixing validator findings, viewing the rendered PNG, `approve`,
`ready`, `correct` and commits. Never rely on a collector summary for AK
content; read the saved files. Verify the manifest before approval.

## 1. Intake and extraction

1. Fetch the supplied page, identify the DFEA key from its title/content and
   verify that the page and user context refer to that feature. Resolve a
   conflicting key before creating folders. DFEA-4758 is the style reference,
   not the default feature to create.
2. Run `init` for a new feature. If it already exists, read and resume it;
   do not initialize again or overwrite existing work.
3. Capture the feature page and **all its diagrams**: embedded/visible image
   exports and native draw.io attachments where available. Discover the
   Confluence tools before use; use the page-with-attachments download tool
   with the review's `sources/` directory. Preserve source filenames or record
   their original-to-local mapping. Do not silently drop unsupported diagrams.
   Delegate the download to `feature-source-collector`.
4. Fetch necessary linked use-case, domain, state, configuration, UI and
   dependency pages and their relevant diagrams. Follow only relevant links,
   not the whole Confluence space. Reuse unchanged snapshots; refresh them
   when the user supplies changed AKs or a newer page revision. The
   coordinator selects the links; `feature-source-collector` fetches them.
5. Save supplementary user descriptions in `sources/additional-context.md`,
   with date and whether they clarify or override an AK. Conflicts need a
   recorded decision, not silent precedence.
6. Maintain `sources/manifest.json` (entries and repository baselines may be
   written by `feature-source-collector`; the coordinator verifies them) with:
   - `feature_url`, `captured_at`, and `status`: `pending`, `complete` or `partial`;
   - pages: URL, page ID, revision when available, local filename;
   - attachments/diagrams: name, MIME type, local file, actual revision/status;
   - relevant repository paths, inspected commits, dirty state and baseline;
   - additional context and missing resources with reasons and their impact.
   Use `null` plus an explicit explanation if a revision was not returned.
   Never infer a revision from a local version number.
7. Do not store credentials, cookies or authentication headers. Use local
   rendering and never send feature data to a third-party diagram renderer.
   If extraction is partial, report the missing evidence and whether it blocks
   architecture decisions. A `partial` manifest is not proof of completeness.

## 2. Initial assessment and stop

Fill `initial/assessment.md` using the bundled template. Remove its pending
marker only after the assessment is complete:

- **Component overview:** one short business-readable statement per component,
  with relevant AK IDs. No API paths, DTOs, Java classes or implementation flows.
- **Architecture decisions:** keep this compact and high-signal — **only real
  architecture decisions (`D1`, `D2`, ...) where two or more viable ways** of
  solving the problem exist (e.g. reusing vs adding a lifecycle flow, merged
  polymorphic API vs separate endpoints, event payload enrichment vs REST
  lookup, local read projection vs synchronous REST call, migration mechanism,
  cross-UI deeplink resolution). Always state the **Decision**, **Alternatives
  considered**, and **Rationale / trade-off**. **Never** record direct AK/feature
  requirements that leave only one path (adding an enum value, adding a required
  domain field, setting fees, uniqueness rules, standard PAMS role matrices),
  obvious baselines ("extend existing services, no new SCS"), mandatory caller
  adaptations already implied by another decision (fold briefly into that
  decision), or scoping/housekeeping notes.
- **Business questions:** separate IDs `B1`, `B2`, ... **only** for genuine
  unresolved or business-decided domain ambiguities/contradictions in the AKs.
  Simple typos or drafting mistakes in an existing architecture table that get
  fixed in place are **not** business clarifications — omit them from
  `decisions.md`, and omit the `Business clarifications` section entirely when
  none remain.

Record only those real decisions in root `decisions.md` using the lean table
(`ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status`).
Do not bloat `decisions.md` with turn-by-turn review transcripts, "Evidence and
interpretation" essays, or approval-form commentary (approvals belong in
`state.json` and `versions.md`). Present the short
overview and open topics in the user's language, using the question tool where
an actual choice is needed, then **stop**. No final HTML, feature architecture
diagram or `v1/` may be created at this stage. Source diagrams are inputs, not
new final architecture diagrams.

Persist the intake locally in Git, scoped only to this feature folder, unless
the user asks to keep it uncommitted. Never push or include unrelated changes.

## 3. Discussion and approval gate

- Record the chosen option, rationale, related AKs, user confirmation/date and
  whether it supersedes an earlier decision. Preserve decision IDs.
- Blocking business questions and architecture choices must be resolved or
  explicitly deferred by the user. A deferral needs impact, owner/dependency
  and agreed treatment in the architecture. Nonblocking open questions remain
  visible; never describe them as resolved.
- Update the assessment to reflect the agreed direction. Once the user
  explicitly approves it and requests the version, call `approve` with a
  faithful note/quote and decision IDs.
- The helper fingerprints the assessment, sources and decisions. Changes to
  these after approval invalidate it; discuss/approve the changed scope again.
  Do not bypass this check by editing `state.json`.

## 4. Numbered architecture version

Run `new-version` with a concise scope/change summary. It creates the next `vN/`,
snapshots inputs/decisions and adds a **Draft** row to `versions.md`. It never
reuses an existing version folder. The explicit output-correction exception
below does not use `new-version`.

Produce, in that folder only:

- `<KEY>-architecture.html`: valid Confluence storage-format content for the
  **existing architecture cell**, including the diagram macro and
  `# | Component | FF? | Description` table, not a full page.
- `<KEY>-architecture.drawio`: the editable native XML source.
- `<KEY>-architecture.png`: the latest actual locally rendered and viewed PNG.
- `documentation-updates.md`: linked domain/use-case/input/config/status pages,
  the exact sections/rows/nodes to update manually and associated architecture IDs.
  Do not edit those pages or architecture repository files.
- `changes.md`: changes from the previous version (or initial assessment),
  changed AKs, decisions affected, added/modified/removed component scope,
  documentation links and compatibility/release implications where relevant.

Use **DFEA-4758's description style**, as captured in the HTML skill's
`references/description-style.md`: lettered sections by domain, actual use
case, endpoint or integration with concrete scope and linked documentation.
Not a Java implementation walkthrough and not vague "adapt service" wording.
Its open points and feature scope are not requirements for this feature.
For an existing FA, this style applies only to new or necessarily changed
parts; preserve all unaffected sections as specified above.

Separate backend `-service` and `-ui` rows; shared types, events, PAMS and release
may have their own rows. `FF?` is Yes/No/TBD at the actual interpreting component,
with partial section coverage explained. Keep table and yellow-marker IDs
identical and stable across versions. Never reuse a removed ID for a different
logical change. Make removals/deferrals explicit in the change log.

Keep Confluence manual additions and real attachment macro metadata. Local v2
does not imply attachment revision 2. Describe the actual uploaded revision or
the intended first publication, and tell the user to attach the source and
replace only the architecture cell.

## 5. Validation, history and persistence

Run the existing HTML, draw.io and marker checks; fix errors and warnings.
Render the latest XML with a real local draw.io/mxGraph renderer and **view**
the result against the bundled visual reference. Validator and render runs may
be delegated to `feature-source-collector`; fixing findings and the visual
review stay with the coordinator. Check routing, labels,
backend/UI separation, colors, glyphs and release markers. Regenerate the PNG
after every source/layout edit and synchronize HTML macro dimensions.

Complete `documentation-updates.md` and `changes.md`. Only after actual visual
review, call `ready` with the renderer and truthful inspection notes. The
helper reruns validators, records hashes/review in `validation.md`, sets the
history row to **Ready**, and fingerprints the complete version.
Also verify the changed-section allowlist and exact preservation of all
unchanged HTML blocks; structural validation alone cannot detect wording drift.

If rendering or evidence remains blocked, retain **Draft** and state the
limitation plainly. Never call `ready` with an approximation, copied preview
or fabricated review. Ready means locally validated, not published or approved
by Confluence.

Commit ready feature artifacts locally, scoped only to this feature folder,
unless the user requests otherwise. Preserve unrelated staged/worktree changes,
never amend old Git commits, and include the standard Copilot co-author trailer.
Do not add a remote or push. `versions.md` is generated between its markers;
preserve manual notes outside them.

## 6. Later iterations

1. From Ready, run `review`. It creates `reviews/v<N+1>/` with copies of the last
   sources marked pending and a fresh impact-assessment template. Initial and
   previous version snapshots stay unchanged.
2. Capture changed pages, diagrams and user context there; update the manifest.
   Compare every changed/removed AK and reopened decision with the prior version.
3. Present the short impact summary, new alternatives and business questions.
   Reuse agreed choices that still hold; do not reopen unrelated decisions.
   Identify the required `#`/lettered deltas and carry all other descriptions
   forward verbatim instead of recreating the component table.
4. Follow the same explicit approval gate and create the next version.
   Record the differences in its `changes.md` and root `versions.md`.

**Review feedback on the published cell.** The architect may edit the
architecture cell on Confluence and then ask for an update. Fetch the current
page revision and diff it against the snapshot to check whether only the
cell changed or AKs changed too. Use the edited cell as the baseline for the
next version and learn the style rules from those edits (see the HTML
skill). Answer every review question with evidence from the AK text and the
code. If an answer would change a decision or clarification, ask the user
first. The helper has only integer versions: a requested "v1.1" becomes the
next version (with `--supersede-draft` from a Draft), labelled as such in
`changes.md`.

If a ready snapshot has been manually changed, the helper refuses a new review.
Inspect the Git diff with the user and preserve those changes; do not restore
or overwrite them automatically. Establish the intended baseline explicitly.

If requirements or decisions change during a Draft, stop generation. With
explicit user agreement, `review <KEY> --supersede-draft` preserves that folder,
marks it **Superseded Draft**, and opens a new impact review for the next
number. Do not edit state or overwrite the draft to bypass renewed approval.

## Explicit output-only corrections to the current version

Ready versions stay immutable by default. If the user **explicitly requests
correcting the current version in place without a new version**, and the
approved assessment, sources and decisions are unchanged, use
`correct <KEY> --note '<actual authorization>'` before editing its outputs
(pass `--update-decisions` as well only when the user explicitly requests
curating/updating `decisions.md` in the current version while keeping sources
and `assessment.md` unchanged, and keep root `decisions.md` synchronized with
`v<N>/decisions.md`).
Do not treat "continue", a routine update request or a recommendation as this
authorization.

The helper verifies the Ready snapshot and approved-input fingerprints,
retains the previous snapshot hash and authorization in correction history,
and reopens only the latest version as Draft. An untouched, freshly generated
next-version review may be discarded; a review with any manual edits is
preserved and blocks the operation.

Record the requested correction in the existing version's `changes.md`, not
by changing its approved input snapshots. Correct only the authorized sections.
If the correction is explicitly HTML-only and the XML is byte-unchanged, keep
the XML and PNG unchanged: verify the existing real-render source hash and
Ready-preview hashes, and view that PNG again. Do not regenerate unaffected
artifacts. If XML or layout changes, rerender and visually inspect the current
XML. Synchronize the HTML and run `ready` again.
This records a new validated snapshot under the same version number.
Commit normally; do not amend the earlier Git commit or fabricate attachment
revisions. Changed AKs, business rules or architecture decisions still require
the normal review/approval/new-version workflow.
