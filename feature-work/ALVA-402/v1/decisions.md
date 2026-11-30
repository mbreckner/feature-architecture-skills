# ALVA-402 - Decisions

| ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status |
|---|---|---|---|---|---|
| D1 | Certificate trigger for BP data change (T2) | Optional `changeType` enum (same values as `RegistrationChangeType`) on `PreziusRegistrationUpdatedEvent` v1.3.0; certificate only for `BUSINESS_PARTNER_CHANGE` | New dedicated event; document-service REST lookup of latest history entry | Reuses existing certificate flow, backward compatible, event stays small | Agreed 2026-11-30 |
| D2 | Infoblatt refresh (T3) | Lazy - touch `modifiedAt` of active registrations, existing on-open check regenerates | Eager regeneration via `PreziusRegistrationDocumentOutdatedEvent` | User direction; keeps DFEA-3318 on-demand design; Chartera stays outdated until opened | Agreed 2026-11-30 |
| D3 | History model (T4) | Reuse `BUSINESS_PARTNER_CHANGE` + changed data categories | New change type `BUSINESS_PARTNER_DATA_CHANGE` | No new change type; existing label "Änderung"; details column differs for legacy owner-change entries | Agreed 2026-11-30 (user chose B over recommended A) |
| D4 | eSHAB publication (T5) | Emit `PreziusPublishRegistrationCommand` v1.1.0 now with trigger `BUSINESS_PARTNER_CHANGE` | Defer to DFEA-4506 implementation | Completes producer side like ALVA-272; name aligned with `RegistrationChangeType`; consumer not yet implemented | Agreed 2026-11-30 |

## Business clarifications

| ID | Question | Resolution | Status |
|---|---|---|---|
| B1 | Notification per registration or per partner | One per partner, with a deeplink per Geschäfts-ID (interpretation of deeplink part) | Resolved 2026-11-30 |
| B2 | Relevant DataHub fields | Names, BP type, legal form, UID (ZXG004), address street/number/zip/city/country | Resolved 2026-11-30 |
| B3 | DFEA-4506 AK4.0 internal notification | Excluded, stays in DFEA-4506 | Resolved 2026-11-30 |
| B4 | Affected registrations | Active registrations only | Resolved 2026-11-30 |
| B5 | Feature flag | Bug fix + history unflagged; notification, certificate, eSHAB behind `PREZIUS_3_0` | Resolved 2026-11-30 |
