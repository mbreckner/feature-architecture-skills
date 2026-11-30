# ALVA-402 - Business partner data change: refresh registration documents, history, notification and eSHAB

Ticket: [ALVA-402](https://jira.bit.admin.ch/browse/ALVA-402) (Bug, deadline 2026-12-09). No architecture
diagram or Confluence HTML is required (see `sources/additional-context.md`).

## Requirement IDs (derived from the ticket, which has no AK numbers)

| ID | Requirement |
|---|---|
| T0 | `DatahubBusinesspartnerUpdatedEvent` with a change of name (person/company), business partner type, legal form, company IDs or address of a business partner with active registrations triggers the behaviour below |
| T1 | External notification to the business partner for all marks/licences, DE/FR/EN/IT text + deeplink to register-ui per Geschäfts-ID |
| T2 | Certificate according to DFEA-3317 in Chartera Output, case "Änderung" + date of change |
| T3 | Public "Infoblatt" (DFEA-3318 PDF summary, export for the public) is updated in Chartera Output |
| T4 | History in register-scs/-ui: "Änderung" + date + what changed (e.g. "Adressänderung") |
| T5 | eSHAB publication according to DFEA-4506 (business case "Änderung") |

## Root cause (code baseline register-scs `36bd3eb3`)

- The DataHub update only refreshes the local business partner copy; no registration row is touched.
- The public PDF summary is regenerated on opening the detail view only if the registration's
  `modifiedAt` is newer than `pdfDocumentId.lastGeneratedAt` (or the document is older than 29 days).
  Therefore the Infoblatt keeps showing the old address.
- Certificates (DFEA-3317) are only created for registration updates caused by an application; the
  certificate "case" text is derived from the application type (new/renewal/deletion).
- The eSHAB command supports only REGISTRATION/RENEWAL/DELETION; DFEA-4506 lists `CHANGE` as future.
  The command consumer/ePublication adapter (DFEA-4506 #3/#4) is not implemented yet.

## Component overview

| Component | Business-level change | IDs |
|---|---|---|
| prezius-register-service | Detect relevant business-partner data changes from DataHub and, for every active registration of the partner: mark it as modified (outdates the Infoblatt), record a history entry with the kind of change, announce the update with the reason "business partner data change", request an eSHAB "Änderung" publication and notify the partner | T0, T1, T3, T4, T5 |
| prezius-register-ui | History table shows "Änderung", date and the changed data (e.g. "Adressänderung"); Infoblatt refresh uses the existing on-open trigger, no change | T3, T4 |
| prezius-document-service | Create the DFEA-3317 certificate for a business-partner data change (case "Änderung" + date) in the partner's language and provide it via Chartera Output | T2 |
| Message types (registry) | `PreziusRegistrationUpdatedEvent` gets an optional update reason; `PreziusPublishRegistrationCommand` gets trigger `CHANGE` | T2, T5 |
| prezius-application-service | No change (consumes registration updates only to refresh its registration reference) | - |
| eSHAB delivery | Out of scope: ePublication submission is DFEA-4506 #3/#4 and must map `CHANGE` to business case `change` when implemented | T5 |

## Architecture decisions

### D1 - How the document-service learns that a certificate for a business-partner change is needed (T2)

| Option | Pros | Cons |
|---|---|---|
| A) Optional update reason (e.g. `BUSINESS_PARTNER_DATA_CHANGE`) on `PreziusRegistrationUpdatedEvent` (v1.3.0) | Reuses existing consumer and certificate flow; backward compatible; small (enum, no data) | Schema bump; existing consumers must ignore the new field |
| B) New dedicated event (e.g. `PreziusRegistrationBusinessPartnerChangedEvent`) | Explicit semantics, no change to an existing contract | New schema, topic, contract config and consumer; more effort before 2026-12-09 |
| C) No contract change; document-service asks register-scs (public API) for the latest history entry on every update without application | No event change | Every non-application update needs an extra call and guessing; fragile, larger API change |

**Recommendation:** A.

**Decision/status:** Open (see `decisions.md`).

### D2 - How the Infoblatt is refreshed (T3)

| Option | Pros | Cons |
|---|---|---|
| A) Lazy: update `modifiedAt` of all active registrations; existing on-open check regenerates the PDF | User's stated direction; reuses DFEA-3318 mechanism; no extra documents for registrations nobody opens | Chartera Output holds the old version until the detail view is opened |
| B) Eager: regenerate document IDs and publish `PreziusRegistrationDocumentOutdatedEvent` immediately | Infoblatt always current in Chartera Output | Bypasses the DFEA-3318 on-demand design; burst of document generations for large partners |

**Recommendation:** A (as instructed by the user).

**Decision/status:** Open, pending confirmation.

### D3 - History model for the business-partner data change (T4)

| Option | Pros | Cons |
|---|---|---|
| A) New change type `BUSINESS_PARTNER_DATA_CHANGE` plus the changed data categories (ADDRESS, NAME, LEGAL_FORM, UID) on the history entry | Clear separation from the legacy owner change; UI can translate each category | New enum value in UI API and UI |
| B) Reuse `BUSINESS_PARTNER_CHANGE` (today: legacy owner change with old partner name, label "Änderung") plus changed data categories | No new change type | Mixes owner transfer and data change; "details" column semantics differ per entry |

**Recommendation:** A.

**Decision/status:** Open.

### D4 - eSHAB publication timing (T5)

| Option | Pros | Cons |
|---|---|---|
| A) Add `CHANGE` to `PreziusPublishRegistrationCommand` (v1.1.0) and emit it now, like the other triggers | Complete producer side; consistent with ALVA-272; DFEA-4506 consumer only needs the `change` mapping | Commands are emitted before a consumer exists (same as today for the other triggers) |
| B) Defer the publication to DFEA-4506 implementation; only record the history now | Smaller scope before 2026-12-09 | T5 not fulfilled; changes until then are never published (no backfill per DFEA-4506) |

**Recommendation:** A.

**Decision/status:** Open.

## Business questions

| ID | Source | Question | Impact | Status |
|---|---|---|---|---|
| B1 | T1 | One notification **per registration** (each with its own Geschäfts-ID deeplink, like existing renewal/deletion notifications) or **one** notification per partner listing all registrations? | Notification design and number of messages | Open - proposed: per registration |
| B2 | T0 | Relevant fields: person first/last name, company name, business partner type, legal form, UID (company ID type ZXG004; other company IDs are not stored), address street/number/zip/city/country. Not relevant: region, phone, e-mail, correspondence language. Correct? | Change detection, avoids notifications for irrelevant changes | Open - proposed as listed |
| B3 | DFEA-4506 AK4.0 | DFEA-4506 "Fall A" requires an **internal** notification to `dbgr_emk_fachadmin` for the same DataHub change; not implemented yet. Include it in ALVA-402 (same trigger) or leave it in DFEA-4506? | Scope before 2026-12-09 | Open |
| B4 | T0 | "Aktiver GP" = partner with at least one active registration; only active registrations get notification, certificate, history and publication. Inactive (expired/deleted) registrations stay untouched? | Scope of affected registrations | Open - proposed: active only |
| B5 | Ticket note (Prezius 3.0) | Feature flag: keep the bug fix (modifiedAt/Infoblatt, history) unflagged and put notification, certificate and eSHAB behind `PREZIUS_3_0` (certificates are already behind it)? | Release/activation | Open - proposed as described |
