# ALVA-402 - Change description (v1)

**Ticket:** [ALVA-402](https://jira.bit.admin.ch/browse/ALVA-402) - prezius-register-scs: Eintragungsbescheinigung wird bei Adressänderung des GPs nicht neu generiert
**Deadline:** 2026-12-09
**Related features:** DFEA-3317 (certificates), DFEA-3318 (PDF summary / Infoblatt), DFEA-4506 (eSHAB publication)
**Decisions:** D1-D4, B1-B5 (see `decisions.md`)

## Problem

A DataHub business-partner update only refreshes the partner copy in prezius-register-scs. The partner's
registrations are not touched, so `Registration.modifiedAt` stays older than `pdfDocumentId.lastGeneratedAt`
and opening the detail view does not regenerate the Infoblatt. There is also no history entry, notification,
certificate or eSHAB publication for the change.

## Overview

| # | Component | FF? | Description |
|---|---|---|---|
| 1 | prezius-register-service | Partly (`PREZIUS_3_0` for C, D) | Detect relevant partner changes; update active registrations, history and events; eSHAB command; notification |
| 2 | prezius-register-ui | No | Show the changed data in the history |
| 3 | prezius-document-service | Yes (`PREZIUS_3_0`, existing) | Certificate for case "Änderung" |
| 4 | Message types | No | `PreziusRegistrationUpdatedEvent` v1.3.0, `PreziusPublishRegistrationCommand` v1.1.0 |

## #1 prezius-register-service

**A) Detect relevant business-partner data changes** (T0, B2) - FF: No
- Runs in every synchronization path that overwrites a stored partner: `DatahubBusinesspartnerUpdatedEvent`, full synchronization at startup (`local`/`dev` only) and the devops full synchronization (`PUT /devops-api/synchronize-business-partners`). Otherwise a change already stored by a full synchronization is lost when the update event is consumed later
- Created event or partner not stored yet: no previous data, so no change is detected
- Full synchronization: load the stored partners in one query, compare in memory; follow-up work only for partners with a relevant change
- Before saving, compare the stored partner with the DataHub data:
  - name: company name, person first/last name (incl. switch between person and company)
  - legal form
  - UID (company ID type ZXG004, as already synchronized)
  - address: street, number, zip code, city, country
- Not relevant: region, phone, e-mail, correspondence language, other company IDs
- A field counts as changed only if the stored value is not empty and the new value differs. Empty -> filled is not a change, e.g. first population of the company/person name fields from ALVA-270; this prevents mass notifications and eSHAB commands at rollout
- UID becoming empty is not a change; expired UIDs are dropped by the mapping and handled by the existing UID-expiration process
- Result: set of changed data categories `ADDRESS`, `NAME`, `LEGAL_FORM`, `UID`
- No relevant change, or no active registration of the partner: store the partner only (current behaviour)

**B) Update all active registrations of the partner** (T3, T4, B4, D1-D3) - FF: No
- Affected: active registrations (`deletedOn` null, not expired) linked to the partner; inactive and legacy-owner registrations stay untouched
- Mark each registration as modified so `modifiedAt` is updated. On the next opening of the detail view, the existing check (`POST /ui-api/registrations/{registrationId}/pdf-documents`, DFEA-3318) detects the outdated Infoblatt and regenerates it (D2)
- Add a history entry (`RegistrationChangeLog`):
  - change type `BUSINESS_PARTNER_CHANGE` (reused, D3), date = today
  - new trigger value in `RegistrationChangeTrigger` for the DataHub business-partner update
  - new field: changed data categories (from A)
- Existing legacy owner-change entries (`BUSINESS_PARTNER_CHANGE` with old partner name) stay unchanged
- Publish `PreziusRegistrationUpdatedEvent` v1.3.0 with `changeType` `BUSINESS_PARTNER_CHANGE` and without application ID (D1)
- Existing publishers also set `changeType` where it is known: renewal -> `RENEWAL`, deletion (application, employee action, UID expiry) -> `DELETION`. Legacy sync, business-partner matching and devops republish leave it `null`
- UI API (`prezius-register-scs-ui-api.yaml`): `RegistrationChangeLogDto` gets the optional list of changed data categories

**C) eSHAB publication** (T5, D4) - FF: `PREZIUS_3_0`
- Emit `PreziusPublishRegistrationCommand` v1.1.0 with trigger `BUSINESS_PARTNER_CHANGE` for each affected registration (no application ID)
- `PublishRegistrationMapper` maps `BUSINESS_PARTNER_CHANGE` instead of rejecting it; `TRANSFER_OF_MARK` stays unsupported
- The ePublication submission is still open in DFEA-4506 (#3/#4). It must map `BUSINESS_PARTNER_CHANGE` to business case `change` ("Änderung / Amendment") with the current partner data

**D) External notification** (T1, B1) - FF: `PREZIUS_3_0`
- One `NotificationCreateNotificationCommand` per partner and relevant change, addressed to the partner (existing business partner role and application ID)
- Texts:
  - DE: "Ihre Angaben wurden in Prezius angepasst."
  - FR: "Vos données ont été modifiées dans Prezius."
  - EN: "Your data have been modified in Prezius"
  - IT: "I vostri dati sono stati modificati in Prezius."
- Contains one deeplink to the register-ui detail view per affected registration, labelled with its Geschäfts-ID (existing link pattern `/views/mark-registrations/{id}` or `/views/licence-registrations/{id}`)

## #2 prezius-register-ui - FF: No

**A) History "Details" column** (T4)
- For `BUSINESS_PARTNER_CHANGE` entries with changed data categories, show the translated categories (DE/FR/EN/IT), e.g. "Adressänderung", "Namensänderung", "Änderung Rechtsform", "Änderung UID"
- Action stays "Änderung"; date as today
- Entries without categories (legacy owner change) keep showing the old partner name
- Applies to mark and licence detail views
- No change for the Infoblatt: the existing call on opening the detail view triggers the regeneration

## #3 prezius-document-service - FF: Yes (`PREZIUS_3_0`, existing)

**A) Certificate for business-partner data change** (T2, D1)
- Consume `PreziusRegistrationUpdatedEvent` v1.3.0
- `changeType` `BUSINESS_PARTNER_CHANGE`: create the DFEA-3317 certificate (Chartera Output DocType MBBLB, correlation = Geschäfts-ID) for the registration
  - language: partner's correspondence language (fallback DE)
  - case text "Änderung" + date of change (event creation date), DE/FR/EN/IT
  - EMK document ID (Fach-ID) generated without application reference
- Application-based updates keep the current behaviour (case from the application type)
- Other updates without application (any other or no `changeType`): no certificate (unchanged)

## #4 Message types (dazit-message-type-registry) - FF: No

- `PreziusRegistrationUpdatedEvent` v1.3.0: optional field `changeType` (`union { null, RegistrationChangeType } = null`), enum with the same values as `RegistrationChangeType` in register-scs: `REGISTRATION`, `RENEWAL`, `DELETION`, `BUSINESS_PARTNER_CHANGE`, `TRANSFER_OF_MARK`. Consumers: prezius-document-service (upgrade required), prezius-application-scs (no upgrade required)
- `PreziusPublishRegistrationCommand` v1.1.0: add `BUSINESS_PARTNER_CHANGE` to `RegistrationPublicationTriggerType`. Producer and future consumer are both prezius-register-scs

## Release and compatibility

- Order: message-type registry -> prezius-document-service -> prezius-register-service -> prezius-register-ui
- No data migration. Existing history entries and registrations are unchanged; there is no backfill for earlier partner changes
- The Infoblatt bug fix (1A, 1B, 2A) works without `PREZIUS_3_0`
