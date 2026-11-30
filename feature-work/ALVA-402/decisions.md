# ALVA-402 - Decisions

| ID | Topic & scope | Decision | Alternatives considered | Rationale / trade-off | Status |
|---|---|---|---|---|---|
| D1 | Certificate trigger for BP data change (T2) | Recommended: optional update reason on `PreziusRegistrationUpdatedEvent` v1.3.0 | New dedicated event; document-service REST lookup of latest history entry | Reuses existing certificate flow, backward compatible, event stays small | Open |
| D2 | Infoblatt refresh (T3) | Recommended: lazy - touch `modifiedAt` of active registrations, existing on-open check regenerates | Eager regeneration via `PreziusRegistrationDocumentOutdatedEvent` | User direction; keeps DFEA-3318 on-demand design; Chartera stays outdated until opened | Open |
| D3 | History model (T4) | Recommended: new change type `BUSINESS_PARTNER_DATA_CHANGE` + changed data categories | Reuse legacy `BUSINESS_PARTNER_CHANGE` | Keeps owner transfer and data change apart; translatable categories | Open |
| D4 | eSHAB publication (T5) | Recommended: add `CHANGE` to `PreziusPublishRegistrationCommand` v1.1.0 and emit now | Defer to DFEA-4506 implementation | Completes producer side like ALVA-272; consumer not yet implemented | Open |

## Business clarifications

| ID | Question | Status |
|---|---|---|
| B1 | Notification per registration or one per partner | Open |
| B2 | Relevant DataHub fields for change detection | Open |
| B3 | Include DFEA-4506 AK4.0 internal notification | Open |
| B4 | Only active registrations affected | Open |
| B5 | Feature-flag split (`PREZIUS_3_0`) | Open |
