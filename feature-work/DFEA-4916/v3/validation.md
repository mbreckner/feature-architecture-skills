# DFEA-4916 - Architecture approval of v3

**Approved (diagram deferred)**, not a fully validated Ready bundle or Confluence publication.

Recorded: 2026-12-16T13:30:21+01:00

Approval: User on 2026-12-16 requested: "make v3 approved, not draft anymore. And create a v4." The confirmation explicitly selected v3_status=approved-diagram-deferred: approve the existing v3 architecture with diagram validation deferred, not a fully validated Ready bundle. User separately authorized restoring only original cached PNG/XLSX inputs from v2; both restored input fingerprints exactly match the original approval. Preserve v3 HTML, draw.io and PNG; record approval without rendering or publication. B20 changes belong in the separate v4.

## HTML validation

```text
/home/markusbreckner/development/projects/others/prezius-feature-work-mb/feature-work/DFEA-4916/v3/DFEA-4916-architecture.html: 2 tables, 11 numbered change rows, 4 macros (code, drawio)
OK - no findings
```

Diagram, marker synchronization and preview validation remain explicitly deferred. No draw.io source or PNG is generated, copied or changed by this operation.

Retained source: `v3/DFEA-4916-architecture.drawio` (SHA-256 `e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96`).

## Earlier validation records

# DFEA-4916 - Validation of v3

The requested HTML delta is complete and validated. The version remains
**Draft** because the user explicitly deferred diagram regeneration: the
retained drawing is structurally valid but still depicts the superseded
billing lookup. The latest inspection also found an already-empty v3 PNG.
No fully diagram-synchronized Ready status or new rendering is claimed.

## Previous artifact checks before profile-row removal

Before the profile-row removal, all three commands completed with exit code 0
and no warnings/findings. The marker result below is historical: #10 is now
removed from the HTML, not from the deferred diagram.

```text
validate_confluence_html.py v3/DFEA-4916-architecture.html
2 tables, 12 numbered change rows, 4 macros (code, drawio)
OK - no findings

validate_drawio.py v3/DFEA-4916-architecture.drawio
63 vertices, 30 edges, 19 change markers
OK - no findings

check_markers.py v3/DFEA-4916-architecture.drawio v3/DFEA-4916-architecture.html
diagram markers (19 cells, 12 distinct): 1, 10, 11, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
table rows      (12 rows, 12 distinct): 1, 10, 11, 2, 3, 4, 5, 6, 7a, 7b, 8, 9
OK - markers and table rows match
```

These are structural checks, not proof of semantic agreement with the retained
diagram. The mechanical collector ran them read-only; the coordinator read
the raw output and recorded it here.

## Exact text preservation

[preservation.json](preservation.json) records the current/baseline HTML
hashes and the complete section comparison. Raw markup blocks, not merely
normalized text, were compared.

- Exactly 17 changed lettered sections and three removed sections; no additions.
- All 17 other lettered sections and two complete rows are verbatim.
- All four structured macros, architect review markers, separate feature-flag
  footer, original scope note and attachment metadata remain exact.
- Only the two approved component-scope labels, the removed profile row and the affected dependency,
  technical-preparation and AK-reference blocks change outside the subsections.
- A separate visible note identifies the retained diagram as deferred.
- [changed-sections.md](changed-sections.md) is generated from the actual current
  HTML blocks, not independently reworded summaries.
- #3E now applies successful handling of an already-CANCELED invoice to both
  automatic and UI/invoice-ID requests, at the user's request.
- #5F uses the user's shorter structure, retaining duplicate-event handling and
  the business-partner response restriction. Timestamp mapping is specified in #5F/#8C;
  early-event delivery now uses the existing error-handling-service retry.
- The previous approved correction changed only #4C, #7aB and #8D in the HTML:
  expandable APPLICATION/AUDIT invoices with source-detail links, and shorter
  contract-only compatibility wording. All other HTML is byte-identical to the
  immediately preceding v3, including #4A/#4B, #7aA, #8B/#8C, #9 and #11.
- The previous permission correction replaces only read by update in #3C's two role bullets,
  adds matching nested role bullets in #4B, and removes #10A/the complete #10
  row. Only the obsolete PAMS sentence in #9B and two #10 AK references change
  outside that scope.
- The previous wording-only correction changes #1A's first bullet and #11A's
  paragraph only. #1A now states how to find the application and store its
  invoice release time; #11A states the event-version update and AUDIT skip.
  The whole-file comparison verifies every other HTML byte is unchanged,
  including #1A's heading/other bullets and all #11 metadata.
- The previous shortening changes only #1A's three bullets. The heading and
  functional scope stay unchanged; every other HTML byte matches the preceding
  v3. Its copy-ready block matches exactly, and HTML validation passes.
- The previous correction adds the expected-audit-missing exception/retry bullet
  to #5F and removes its resolved early-event open point. All other HTML,
  including the pending EMKG/GWG business question, remains byte-identical.
- The previous correction updates only #5F's timestamp rule, adds #8C's
  identity.created release-time semantics, and closes the resolved timestamp
  and previously user-validated contract/rollout points. Every other HTML byte,
  including #1A and the business question, is unchanged.
- The latest architect-provided correction adds only the CancelApplicationUseCase
  link to #1C's second bullet. Its wording and header stay unchanged, as does
  every other HTML byte. The full copy-ready block matches the current HTML.

Current HTML SHA-256:
`51cc65e081034662c9cebfda6c98b7b1536d6fd333ed3595dcc093454c0063de`.
Registered edited-v2 HTML SHA-256:
`5504c30f65a589c9a62e599b17083b563ddca7040502652850977688991bb456`.

## Workflow and source integrity

The authorized guarded-adoption helper and existing workspace behavior passed
`python3 -B scripts/run_tests.py`: **64 tests passed**. Tests cover both feature
layouts, explicit authorization, exact/stale hashes, unchanged approved inputs,
older Ready protection, retained output bytes and correction history. Normal
validation still applies after adoption.

The coordinator also verified:

- Ready v1 snapshot remains
  `bb23f62fb53d897892f9f3e663872a709afd41de398a75e01252c37b04ca71b6`.
- Registered Ready v2 remains
  `dfe103729d314651188141b37d729c612a175d6f630dfdd243472d58f0b054a7`.
- V3 approved assessment/source/decision fingerprints match the recorded
  approval; root decisions and the version snapshot are identical.
- All 38 inherited pages and 117 attachment references resolve locally; page,
  attachment and missing-resource entries are unchanged. Manifest status
  honestly remains partial, without a new live Confluence capture.
- Scoped `git diff --check` passes. No application repository was modified.

## Retained diagram provenance

V3 XML and rendering.json are byte-identical to v2. The actual local mxGraph
rendering report still matches that XML; no new renderer was run.

The current v3 PNG is empty, already in commit
`9f7f6535ff9e75da8ddbad5926e63e26fdbda5be`. This supersedes the earlier report
that it matched v2. All three v3 artifacts match their pre-correction committed
bytes; none was modified or regenerated during this correction.

| Artifact | SHA-256 |
|---|---|
| Draw.io | `e9892940bbc6bb475670da998fd3e3abdd545bcdf40cb463c1e074fe37d50a96` |
| PNG (pre-existing empty file) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| rendering.json | `3badace8ed15e61f2831109628a52bd08a4b755fc9b4ad99ebe232fe62eb897c` |

The available v2 preview has SHA-256
`935e400af52b309eb9b4fa62397a71ab9f56ab140b60d46c855780b50c6cd3b2`;
it was viewed during v2 baseline registration. It is not presented as a
newly reviewed or updated v3 architecture drawing. No attachment
revision, diagram bounds or macro identifiers were fabricated or changed.

## Latest correction checks

The HTML validator passes. The marker checker identifies only the retained
diagram's #10 marker without a matching HTML row, as expected after omitting
the profile scope. Diagram work remains deferred; no matching-marker or Ready
claim is made for the current HTML.

```text
validate_confluence_html.py: exit 0
2 tables, 11 numbered change rows, 4 macros (code, drawio)
OK - no findings

check_markers.py: exit 1
diagram markers: 19 cells, 12 distinct
table rows: 11 rows, 11 distinct
ERROR marker '10' has no row in the HTML table
```

This is the sole marker finding. The XML, PNG and rendering report remain
byte-identical to the pre-correction committed files.

The exact raw-block comparison verifies 17 changed, three removed and 17 verbatim lettered
sections against v2, plus two verbatim complete rows. Section boundaries run
from the heading's opening tag through the last element's closing tag; no
wording or internal markup is normalized.

The previous whole-file check allows only the exact #1A first-bullet replacement
and #11A paragraph replacement. Every other byte equals the saved preceding v3
HTML (SHA-256 `20df6adb524a4b8dbe4272b153e8a1e615fcc4b2f05edc1493c313d657de4b45`).
The previous permission correction was independently verified for its exact
two read-to-update replacements and directly obsolete references. Copy-ready
blocks, macros and review markers match exactly. Scoped `git diff --check`
passes. No application build or new workspace test run is needed for these
two documentation-only wording changes.

The previous whole-file check allows only the three shortened #1A bullets.
All remaining bytes match the preceding v3 HTML (SHA-256
`c6b574c465dd4d6804c9e74d6c2149b5016253408c04347170d7c7c447d0b548`).
The #1A copy-ready block matches the HTML exactly. The HTML validator again
reports 11 numbered rows, four macros and no findings. Section inventories,
diagram artifacts and the previously recorded marker mismatch are unchanged.

The previous whole-file check allows only the #5F retry-bullet addition and
removal of the resolved early-event question. All other HTML bytes match the
preceding v3 (SHA-256
`d982efe5133d0215c6fed53d7e5884a1e1b29705df98bdbad0dc4c0c60a9141c`).
All 15 full copy-ready subsections and the open-points block match the current
HTML. The validator reports 11 numbered rows, four macros and no findings;
scoped whitespace checks pass. Diagram hashes and row IDs are unchanged,
so the already recorded deferred marker #10 finding is unaffected.

The previous whole-file comparison allows only #5F's exact timestamp-bullet
replacement, #8C's added release-time bullet and the replacement of the resolved
technical points by "No open technical architecture points." Every other HTML
byte matches the preceding v3 (SHA-256
`8fec53d34f097bd5e9d643ccac65bac3e4486c52e95729779e04633729295601`).
All 16 full copy-ready subsections and the technical-points block match the
current HTML. Validation reports 11 numbered rows, four macros and no findings;
scoped whitespace checks pass. The unchanged diagram hashes and row IDs leave
the recorded deferred marker #10 finding unaffected.

The latest whole-file comparison verifies exactly one link wrapper added in
#1C's second bullet; all other bytes match the preceding v3 HTML (SHA-256
`36eaec01d59490c8934de07007dc0f88143f9932bb639ba1e28b39b3239bf3fd`).
The user supplied the specific page URL after editing Confluence; this is not
a claim of a full-page synchronization or a new Confluence revision capture.
All 16 full copy-ready subsections match. The HTML validator reports 11
numbered rows, four macros and no findings. Scoped whitespace checks cover the
feature artifacts and three edited skill sources and pass. Source skill diffs
were reviewed: they add only the direct-use-case-link convention, without
retroactive changes to unrelated FA sections. Personal skills were not deployed.

## Local evidence for timestamp mapping

These are read-only observations, not a claim that the new release behavior
is implemented:

- Registry at `c0cf9f39e98149124f59d2c468e9b6b59ad51cd8`:
  `PreziusInvoiceCreatedEvent_v1.7.0.avdl` uses the standard event identity and
  has no timestamp payload. `PreziusInvoicePaidEvent_v1.1.0.avdl` declares
  `payload.paidAt` as `timestamp_ms`.
- Billing at `28d96c6ad86595dfd530b53b86d09524b6221162`:
  `PreziusInvoiceCreatedEventBuilder` uses the standard Avro event builder;
  `KafkaMessageAdapter.publishInvoiceCreatedEvent` builds the event before
  sending it through the transactional outbox.
  `PajarInvoicePaidEventAdapter` already reads `identity.created` as an Instant.
  The existing dirty `Invoice.java` remains untouched.
- Audit at `71a80cbe904066751d9f85da0a4cf83baed5d9fe`:
  `PreziusFileEventMapper` already maps `identity.created` to domain timestamps,
  converting Instant to LocalDateTime using the service's existing zone.
  Its unrelated dirty lifecycle controller remains untouched.

The new #8C requirement is that the producer records the release/direct-
REQUESTED business time in the existing identity.created metadata. Consumers
reuse existing timestamp conversion and retain that instant on retry/replay.
No new timestamp payload field, timezone policy, registry edit or application
implementation was introduced. Contract/rollout validation is the user's
explicit confirmation; it is not inferred from these local reads.

## Code evidence for #4C/#7aB/#8D

These are local checkout observations, not a fresh remote or Confluence capture:

| Repository | Inspected HEAD | Evidence |
|---|---|---|
| prezius-billing-scs | `28d96c6ad86595dfd530b53b86d09524b6221162` | `prezius-billing-ui/src/app/components/invoices/invoices.component.ts:327-339` explicitly suppresses APPLICATION nested rows; `:424-439` currently routes other non-MANUAL items to order billing details. Neither is the intended APPLICATION/AUDIT source-detail navigation. The unrelated dirty `Invoice.java` was not edited. |
| prezius-input-scs | `25e5ef1d577cd5badd982092a4bb90442400eac1` | `PreziusBillingCreatedEventAdapter.java:25` already gates document creation on MANUAL. `prezius-input-service/pom.xml` uses event version 1.6.0; only its contract dependency needs upgrading to understand AUDIT. |
| dazit-message-type-registry | `c0cf9f39e98149124f59d2c468e9b6b59ad51cd8` | `PreziusBillingCreatedEvent_v1.6.0.avdl` declares a BillingType enum without AUDIT or an enum default. Old readers cannot rely on the MANUAL check to avoid decoding an unknown symbol. The new enum version retains the agreed BACKWARD compatibility stage. |
| prezius-document-service | `4f564e116a7b9a29585cdbebed177d96616d149e` | The adapter converts BillingType by name before invoking the use case; its local enum lacks AUDIT. #11's adaptation is still required. |
| prezius-reporting-scs | `7f903c1af3f0cd4050d6cb058a557ce72f6f7365` | Another billing-created reader converts by name to a local enum without AUDIT; its dependency is 1.2.0. Reader/mapping compatibility is an additional rollout check, not an agreed audit reporting feature. |

The saved `Create invoice item for auditCase` page (2056946719, revision 6)
and its native flow explicitly publish billing-created with the DRAFT invoice.
No application code, schema registry or approved source snapshots were changed.
